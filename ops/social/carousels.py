# Weekly IG/FB carousels: 1080x1350, navy/gold, Save One Person heart logo.
# python3 ops/social/carousels.py  -> public/social/week-2026-12-07/carousel-<day>-<n>.jpg (week of Dec 7)
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'public/social/week-2026-12-07')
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
 'mon-john-schoueten': [
  ('cover', 'MIRACLE STORY', 'She read one alert. He got his life back.', 'A true miracle from the Save One Person archive'),
  ('text', None, 'John Schoueten of New Jersey had been in kidney failure for two years.', 'He needed a living kidney donor.'),
  ('text', None, 'Save One Person sent out a Save One Alert with his story.', None),
  ('text', None, 'Tami Brody, in Oklahoma, read it.', 'She had never met John.'),
  ('text', None, 'She reached out, got tested, and she was a match.', 'Surgery: NewYork-Presbyterian, in February.'),
  ('text', None, 'Years later, John is alive, healthy and working for the U.S. Army.', 'One story. One stranger. One life.'),
  ('cta', 'BE THE NEXT TAMI BRODY', 'Could you be someone\'s living kidney donor?', 'saveonepersonnow.org/become-a-donor'),
 ],
 'tue-myths-3': [
  ('cover', 'MYTH vs FACT', '3 myths about living kidney donation', 'What really happens, step by step'),
  ('myth', None, 'If I offer, I have to decide on the spot.', 'The evaluation usually takes about two days of tests, and you can stop at any time. You also get an Independent Living Donor Advocate whose job is to protect you.'),
  ('myth', None, 'Donating means a big surgery and a long hospital stay.', 'Almost every donor today has laparoscopic surgery through small incisions. Most stay in the hospital one to three days.'),
  ('myth', None, "Once you donate, you're on your own.", 'Transplant centers check on donors after surgery, usually at about six months, one year and two years.'),
  ('cta', 'LEARN THE STEPS', 'How living kidney donation works', 'Read the step-by-step guide:\nsaveonepersonnow.org/blog\n\nGeneral information, not medical advice.'),
 ],
 'wed-health-hacks-3': [
  ('cover', 'HEALTH HACK', '5 Health Hacks from the Save One Person Archive', 'Save this for tomorrow morning'),
  ('text', 'HACK 1', 'Filter your shower water.', 'You filter the water you drink. What about the water you shower in?'),
  ('text', 'HACK 2', 'Start with lemon water.', '"Two to four glasses of water in the morning with lemon squeezed in it."'),
  ('text', 'HACK 3', 'Angry? Take two deep breaths.', 'Breathe in deeply, then take another deep breath before you say a word.'),
  ('text', 'HACK 4', 'Count your blessings twice a day.', 'Every morning and every night, list 5 to 10 things you are grateful for.'),
  ('text', 'HACK 5', 'Create a magic moment.', 'A moment you will remember for the rest of your life.'),
  ('cta', 'MORE HEALTH HACKS', 'Watch them all free', 'saveonepersonnow.org/health-hacks\n\nPersonal tips, not medical advice. Ask your doctor.'),
 ],
 'thu-course-day2': [
  ('cover', 'MIRACLE LESSON · DO THE WORK', 'Miracles rarely land on people who are sitting still.', 'From the course How to Create a Miracle by Lauren Finkelstein'),
  ('text', 'THE LESSON', 'Do your part with everything you have.', 'Then let go and let G-d take over.'),
  ('text', None, 'Work and faith aren\'t opposites.', 'They are two hands clapping.'),
  ('text', 'TRY IT: THE MIRACLE ACTION LIST', 'Write your miracle at the top of a page.', 'List every action you could take toward it, big and small. Aim for 15.'),
  ('text', None, 'Circle the 5 that would make the biggest difference.', 'Do the first one today, before you go to sleep.'),
  ('text', 'TOO TIRED?', 'Do one five-minute action.', 'Momentum gives energy back.'),
  ('cta', 'FREE, NO SIGN-UP', 'Start the course with Day 1 free', 'saveonepersonnow.org/\nmiracle-course/free-lesson'),
 ],
 'fri-ronald-richman': [
  ('cover', 'MIRACLE STORY', 'He spent his life saving lives. Then he needed his saved.', 'A true miracle from the Save One Person archive'),
  ('text', None, 'Dr. Ronald Richman, an internist from New York, needed a kidney.', None),
  ('text', None, 'PIX11\'s Howard Thompson featured his Save One Alert on Help Me Howard.', None),
  ('text', None, 'A total stranger in Florida was watching.', 'That stranger gave him a kidney.'),
  ('text', None, 'Four years later, Dr. Richman was doing great,', 'grateful for his health, his wife Karen, and watching his children grow up.'),
  ('cta', 'ONE STORY ON TV', 'can reach the one person who says yes.', 'Help us tell the next story:\nsaveonepersonnow.org/donate'),
 ],
 'sat-myths-4': [
  ('cover', 'MYTH vs FACT', '3 more myths about living kidney donation', 'Share this with someone who has said "I could never."'),
  ('myth', None, "Donating would cost me my paycheck and travel.", 'The National Living Donor Assistance Center can help eligible donors with travel, lost wages and dependent care. Ask the transplant center\'s financial coordinator.'),
  ('myth', None, "Kids don't need kidney transplants.", 'William Fritts is 3. He does 10 hours of dialysis every night and needs a living kidney donor with type O blood.'),
  ('myth', None, 'Hardly anyone is waiting.', 'More than 94,000 people in the United States are waiting for a kidney transplant. A living donor is often the fastest path.'),
  ('cta', 'COULD YOU BE WILLIAM\'S DONOR?', 'See if you can help', 'saveonepersonnow.org/help-william'),
 ],
 'sun-90-second-rule': [
  ('cover', 'HEALTH HACK', 'The 90-second rule', "Lauren's simple way to stop stress from running your day"),
  ('text', None, '"Stress kills. Stress turns people\'s hair gray."', '"Stress is a silent killer." - Lauren Finkelstein'),
  ('text', 'THE RULE', "You're not allowed to stay angry for more than 90 seconds.", 'Something Lauren learned at a Tony Robbins seminar.'),
  ('text', 'STEP 1', 'Notice the moment you feel overly stressed.', 'Start the 90-second clock.'),
  ('text', 'STEP 2', 'Put your hands on your heart.', None),
  ('text', 'STEP 3', 'Think about all the things you\'re grateful for.', 'Not the things that make you angry.'),
  ('cta', 'TRY IT TODAY', 'Then watch more Health Hacks', 'saveonepersonnow.org/health-hacks\n\nPersonal tip, not medical advice.'),
 ],
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for day, slides in DAYS.items():
        for i, (k, kick, t, b) in enumerate(slides, 1):
            slide(k, kick, t, b, i, len(slides)).save(os.path.join(OUT, f'carousel-{day}-{i}.jpg'), quality=90)
        print(day, len(slides))
