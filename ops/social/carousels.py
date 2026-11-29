# Weekly IG/FB carousels: 1080x1350, navy/gold, Save One Person heart logo.
# python3 ops/social/carousels.py  -> public/social/week-2026-11-30/carousel-<day>-<n>.jpg
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'public/social/week-2026-11-30')
NAVY, NAVY2, GOLD, WHITE = (11, 31, 58), (20, 48, 88), (245, 197, 66), (255, 255, 255)
PB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
IR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf' if os.path.exists('/usr/share/fonts/opentype/inter/Inter-Regular.otf') else IB
LOGO = Image.open(os.path.join(ROOT, 'ops/email/save-one-person-heart-logo.png')).convert('RGBA')
W, H = 1080, 1350

def bg():
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    for yy in range(H):  # soft vertical gradient
        t = yy / H; d.line([(0, yy), (W, yy)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))
    d.rectangle([0, 0, W, 14], fill=GOLD)
    return im, d

def wrap(d, text, font, maxw):
    lines = []
    for para in text.split('\n'):
        words, cur = para.split(), ''
        for w_ in words:
            t = (cur + ' ' + w_).strip()
            if d.textlength(t, font=font) <= maxw: cur = t
            else: lines.append(cur); cur = w_
        lines.append(cur)
    return lines

def block(d, text, y, size, col, font=PB, maxw=900, lh=1.22, center=False):
    f = ImageFont.truetype(font, size)
    for ln in wrap(d, text, f, maxw):
        x = (W - d.textlength(ln, font=f)) / 2 if center else 90
        d.text((x, y), ln, font=f, fill=col); y += int(size * lh)
    return y

def footer(im, d, i, n):
    lg = LOGO.copy(); lg.thumbnail((200, 100)); d.rounded_rectangle([74, H - 166, 74 + lg.width + 32, H - 166 + lg.height + 32], radius=22, fill=WHITE); im.paste(lg, (90, H - 150), lg)
    f = ImageFont.truetype(IB, 30)
    t = 'Saveonepersonnow.org'; d.text((W - 90 - d.textlength(t, font=f), H - 120), t, font=f, fill=GOLD)
    if i < n:
        f2 = ImageFont.truetype(IB, 26); s = f'{i}/{n}  →'
        d.text((W - 90 - d.textlength(s, font=f2), 50), s, font=f2, fill=(200, 210, 230))

def slide(kind, kicker, title, body, i, n):
    im, d = bg()
    if kicker:
        f = ImageFont.truetype(IB, 30); tw = d.textlength(kicker, font=f)
        d.rounded_rectangle([90, 120, 90 + tw + 40, 172], radius=26, fill=GOLD); d.text((110, 128), kicker, font=f, fill=NAVY)
    if kind == 'cover':
        y = block(d, title, 360, 92, WHITE, maxw=900, lh=1.12)
        d.rectangle([90, y + 30, 250, y + 40], fill=GOLD)
        if body: block(d, body, y + 80, 40, GOLD, font=IB, maxw=900)
    elif kind == 'myth':
        y = 330
        f = ImageFont.truetype(IB, 34); d.text((90, y), 'MYTH', font=f, fill=(255, 140, 140))
        y = block(d, title, y + 60, 56, WHITE, maxw=900) + 50
        d.text((90, y), 'FACT', font=f, fill=GOLD)
        block(d, body, y + 60, 44, (225, 232, 245), font=IB, maxw=900, lh=1.35)
    elif kind == 'cta':
        y = block(d, title, 400, 76, WHITE, maxw=900, lh=1.15) + 40
        block(d, body, y, 44, GOLD, font=IB, maxw=900, lh=1.35)
    else:  # text slide
        y = block(d, title, 380, 68, WHITE, maxw=900, lh=1.2)
        if body: block(d, body, y + 50, 42, GOLD, font=IB, maxw=900, lh=1.35)
    footer(im, d, i, n)
    return im

DAYS = {
 'mon-stuart-zimmer': [
  ('cover', 'MIRACLE STORY', 'He was told his chances were slim.', 'A true miracle from the Save One Person archive'),
  ('text', None, 'Stuart Zimmer, a father of three, needed a second kidney.', None),
  ('text', None, 'His wife refused to accept the odds.', 'She contacted outlet after outlet.'),
  ('text', None, 'Save One Person sent his story to the media.', '1010 WINS put it on the air.'),
  ('text', None, 'Hundreds called the hospital.', 'Regina Grebb became his living kidney donor.'),
  ('text', None, 'Stuart went on to have more children.', 'One story. One stranger. One life.'),
  ('cta', 'TOMORROW IS GIVING TUESDAY', 'Help us tell the next story.', 'Be someone\'s miracle:\nsaveonepersonnow.org/donate'),
 ],
 'tue-myths-1': [
  ('cover', 'MYTH vs FACT', '5 myths about living kidney donation', 'Swipe before you say "I could never."'),
  ('myth', None, 'Only family members can donate a kidney.', 'Friends, coworkers and even complete strangers can be living kidney donors.'),
  ('myth', None, "If I'm not a match, I can't help.", 'Through a paired kidney exchange (a "kidney swap"), you donate to a patient who matches you, and your loved one gets a kidney from a donor who matches them.'),
  ('myth', None, "You can't live a normal life with one kidney.", 'Most people live a full, healthy life with one kidney. The transplant center does a careful medical evaluation first.'),
  ('myth', None, 'The donor pays for the testing and surgery.', "Testing is usually at no cost to the donor, and medical costs are usually covered by the recipient's insurance."),
  ('myth', None, 'If I get tested, I have to go through with it.', 'Signing up never commits you. A potential donor can stop at any time, for any reason.'),
  ('cta', "IT'S GIVING TUESDAY", 'Could you be someone\'s miracle?', 'Join our living kidney donor list:\nsaveonepersonnow.org/become-a-donor'),
 ],
 'wed-health-hacks-1': [
  ('cover', 'HEALTH HACK', '5 Health Hacks from the Save One Person Archive', 'Simple habits Lauren swears by'),
  ('text', 'HACK 1', 'Juice one day a week.', 'Give your body a much-needed break from digesting.'),
  ('text', 'HACK 2', 'Go barefoot.', 'No socks, no shoes. Feet on the sand or the grass. It\'s called earthing.'),
  ('text', 'HACK 3', 'Start the day with lemon water.', 'One of Lauren\'s favorite morning habits.'),
  ('text', 'HACK 4', 'Try Energy Soup.', 'The blended green soup at the Ann Wigmore Institute in Puerto Rico. "Energy Soup here is medicine."'),
  ('text', 'HACK 5', 'Protect your sleep.', 'Make rest a priority, not an afterthought.'),
  ('cta', 'MORE HEALTH HACKS', 'Watch them all free', 'saveonepersonnow.org/health-hacks\n\nPersonal tips, not medical advice. Ask your doctor.'),
 ],
 'thu-course-day1': [
  ('cover', 'FREE LESSON · DAY 1', 'How to pray for a miracle', 'From the course How to Create a Miracle by Lauren Finkelstein'),
  ('text', 'A TRUE MIRACLE', 'Heshy Fellig needed a living kidney donor and couldn\'t find one.', 'He flew to the Holy Land to pray.'),
  ('text', None, 'Soon after, a Save One Person alert ran in an email called Joke of the Day.', 'A Catholic woman from Alabama became his living kidney donor.'),
  ('text', 'THE LESSON', 'Every miracle begins with a clear request.', 'Prayer turns a cloud of worry into words.'),
  ('text', 'TRY IT: THE ONE-SENTENCE PRAYER', 'Finish this sentence:\n"Please help me with..."', 'Then add: "And I will do my part by..."'),
  ('text', None, 'Say both lines out loud every morning for 12 days.', 'Notice what shows up.'),
  ('cta', 'FREE, NO SIGN-UP', 'Take Day 1 free', 'saveonepersonnow.org/miracle-course/free-lesson'),
 ],
 'fri-bonnie-larossa': [
  ('cover', 'MIRACLE STORY', 'She wanted to save one man. She saved a chain of lives.', 'A true miracle from the Save One Person archive'),
  ('text', None, "PIX11's Help Me Howard aired Steven Scarduzio's story.", 'He needed a living kidney donor.'),
  ('text', None, 'Bonnie Larossa saw it and stepped forward to be his living kidney donor.', None),
  ('text', None, 'The hospital asked her to join a kidney swap instead.', 'One donor started a chain.'),
  ('text', None, 'Lives were saved, all along the chain.', 'Everyone in it was a miracle maker.'),
  ('cta', "YOU DON'T HAVE TO BE A MATCH", 'Start your own chain of miracles.', 'saveonepersonnow.org/become-a-donor'),
 ],
 'sat-myths-2': [
  ('cover', 'MYTH vs FACT', '3 more myths about living kidney donation', 'Share this with someone who has said "I could never."'),
  ('myth', None, "I'm probably too old or not healthy enough.", 'Every transplant center sets its own guidelines. The only way to know is to ask. Asking is free and private.'),
  ('myth', None, 'People get paid for donating a kidney.', 'Buying or selling organs is illegal in the United States. Living donation is a gift, freely given.'),
  ('myth', None, "Unless I donate, I can't save a life.", 'Many miracles began when someone simply shared a story. Sharing can reach the one person who is a match.'),
  ('cta', 'SHARE A STORY TODAY', 'See who needs a living donor right now', 'saveonepersonnow.org/urgent-requests'),
 ],
 'sun-health-hacks-2': [
  ('cover', 'HEALTH HACK', '5 more Health Hacks from the Save One Person Archive', 'Small habits, big difference'),
  ('text', 'HACK 1', 'Take one deep breath.', 'The power of breath: slow down and reset.'),
  ('text', 'HACK 2', 'Pause for gratitude.', 'A simple reminder to combat stress.'),
  ('text', 'HACK 3', 'Try an infrared sauna.', "One of Lauren's favorite Health Hacks."),
  ('text', 'HACK 4', 'Take a wheatgrass shot.', 'A favorite at the Ann Wigmore Institute in Puerto Rico.'),
  ('text', 'HACK 5', 'Lift something heavy.', 'Weight training builds muscle as you age.'),
  ('cta', 'MORE HEALTH HACKS', 'Watch them all free', 'saveonepersonnow.org/health-hacks\n\nPersonal tips, not medical advice. Ask your doctor.'),
 ],
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for day, slides in DAYS.items():
        for i, (k, kick, t, b) in enumerate(slides, 1):
            slide(k, kick, t, b, i, len(slides)).save(os.path.join(OUT, f'carousel-{day}-{i}.jpg'), quality=90)
        print(day, len(slides))
