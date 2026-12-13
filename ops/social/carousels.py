# Weekly IG/FB carousels: 1080x1350, navy/gold, Save One Person heart logo.
# python3 ops/social/carousels.py  -> public/social/week-2026-12-14/carousel-<day>-<n>.jpg (week of Dec 14)
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'public/social/week-2026-12-14')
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
 'mon-elaine-deleon': [
  ('cover', 'MIRACLE STORY', 'One TV story. Hundreds of phone calls.', 'A true story from the Save One Person archive'),
  ('text', None, 'Elaine DeLeon, a mom, was in a desperate search for a living kidney donor.', None),
  ('text', None, 'Save One Person sent out a Save One Alert with her story.', 'FOX 5 put it on the air.'),
  ('text', None, 'Hundreds of people called, wanting to help her.', 'So many that the hospital had to turn people away.'),
  ('text', None, 'Elaine later found her living kidney donor,', 'and celebrated Thanksgiving with her kids.'),
  ('text', 'THE LESSON', 'People are ready to help.', 'They just need to hear the story.'),
  ('cta', 'NOT A MATCH? STILL READY?', 'Join our Ready to Help list', 'saveonepersonnow.org/ready-to-help'),
 ],
 'tue-myths-5': [
  ('cover', 'MYTH vs FACT', '3 myths about living kidney donation', 'Swipe before you scroll past'),
  ('myth', None, 'Kidneys only come from people who have died.', 'A kidney can also come from a living donor. For many patients, a living donor is the fastest path to a transplant.'),
  ('myth', None, 'Recovery takes months and months.', 'Recovery is different for everyone. University of Utah Health tells donors to take it easy for two to three weeks after going home; full recovery usually takes up to four weeks.'),
  ('myth', None, "Sharing a post can't really help.", 'Every donor in our success stories was found because someone told a story: on TV, on the radio, in the news or in an email alert.'),
  ('cta', 'SHARE ONE STORY TODAY', 'Someone is waiting for a living kidney donor', 'saveonepersonnow.org/urgent-requests\n\nGeneral information, not medical advice.'),
 ],
 'wed-health-hacks-4': [
  ('cover', 'HEALTH HACK', '5 Health Hacks from the Save One Person Archive', 'Small swaps Lauren swears by'),
  ('text', 'HACK 1', 'Start with water and lemon.', '"Two to four glasses." Then celery juice 30 minutes later.'),
  ('text', 'HACK 2', 'Spray perfume on your clothes, not your skin.', 'A tip Lauren learned from Loren Lahav.'),
  ('text', 'HACK 3', 'Or wear essential oils as perfume.', 'Rose, vanilla, jasmine or lavender.'),
  ('text', 'HACK 4', 'Choose natural deodorant and natural makeup.', None),
  ('text', 'HACK 5', 'Pick plant-based detergent, soaps and shampoos.', '"We want to tip the scales in our favor."'),
  ('cta', 'MORE HEALTH HACKS', 'Watch them all free', 'saveonepersonnow.org/health-hacks\n\nPersonal tips, not medical advice. Ask your doctor.'),
 ],
 'thu-course-day3': [
  ('cover', 'MIRACLE LESSON · HAVE FUN', 'Joy changes your state. Your state changes what\'s possible.', 'From the course How to Create a Miracle by Lauren Finkelstein'),
  ('text', 'A TRUE STORY', 'Before a frightening surgery, Lauren took a helicopter ride over New York City.', 'And asked for ABBA\'s Dancing Queen in the operating room.'),
  ('text', None, 'Fear makes us small and stiff.', 'Joy makes us expand.'),
  ('text', 'TRY IT: THE 10-MINUTE STATE CHANGE', 'Rate how you feel right now, 1 to 10.', 'Then put on a song that makes you want to move, and dance for the whole song.'),
  ('text', None, 'Watch or read something that makes you laugh for five minutes.', 'Rate yourself again. Write down what helped most.'),
  ('text', 'NO TIME FOR FUN?', 'Fun can take three minutes.', 'One song, one call, one silly moment.'),
  ('cta', 'FREE, NO SIGN-UP', 'Start the course with Day 1 free', 'saveonepersonnow.org/\nmiracle-course/free-lesson'),
 ],
 'fri-hodaya-amran': [
  ('cover', 'MIRACLE STORY', 'From Brooklyn to London to Israel.', 'One story crossed an ocean'),
  ('text', None, 'Richard Woontyler, a Brooklyn father of eight, needed a kidney.', None),
  ('text', None, '1010 WINS and Vos Iz Neias shared his Save One Alert.', None),
  ('text', None, 'A London mother of five named Tzivia saw it and stepped forward.', None),
  ('text', None, 'In the end, she matched with someone else:', 'Hodaya Amran, a 10-year-old girl in Israel.'),
  ('text', None, 'The transplant was a success.', 'Donor and child are both doing well.'),
  ('cta', 'ONE STORY CAN CROSS AN OCEAN', 'Help us tell the next one', 'saveonepersonnow.org/donate'),
 ],
 'sat-myths-6': [
  ('cover', 'MYTH vs FACT', '3 myths about kidney swaps', 'For anyone who has heard "not a match"'),
  ('myth', None, 'A kidney swap is a kind of payment.', 'A swap is a gift for a gift, never a payment. Buying or selling organs is illegal.'),
  ('myth', None, 'A swap only helps two people.', 'Sometimes a chain begins with one person who wants to donate to anyone. One gift can turn into several transplants.'),
  ('myth', None, 'Donors in a swap skip the medical checks.', 'A donor in a swap goes through a full medical evaluation first, and can stop at any time.'),
  ('cta', 'NOT A MATCH? YOU CAN STILL SAVE JEFF', 'Jeffrey Sorrell needs a living kidney donor', 'saveonepersonnow.org/jeff\n\nGeneral information, not medical advice.'),
 ],
 'sun-75-hard': [
  ('cover', 'HEALTH HACK', '75 Hard: Lauren\'s accountability challenge', '"Pushing yourself physically to see what you\'re capable of."'),
  ('text', 'FOR 75 DAYS', 'No sugar.', 'And follow a diet.'),
  ('text', 'EVERY DAY', 'Drink a gallon of water.', 'Read 10 pages of a book.'),
  ('text', 'EVERY DAY', 'Exercise twice.', 'Once inside and once outside.'),
  ('text', 'EVERY DAY', 'Weigh yourself and take a picture.', None),
  ('text', 'THE HONEST PART', '"I\'ve done this challenge several times. I have not been able to finish it."', 'Lauren does it to stay accountable to her own body.'),
  ('cta', 'WHO\'S IN?', 'Comment "75" if you\'ll try it with Lauren', 'saveonepersonnow.org/health-hacks\n\nPersonal tip, not medical advice. Check with your doctor first.'),
 ],
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for day, slides in DAYS.items():
        for i, (k, kick, t, b) in enumerate(slides, 1):
            slide(k, kick, t, b, i, len(slides)).save(os.path.join(OUT, f'carousel-{day}-{i}.jpg'), quality=90)
        print(day, len(slides))
