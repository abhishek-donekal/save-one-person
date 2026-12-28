# Person of the Week Mon Dec 28: William (#1) + Justin Lepri (#2). 1080x1350 JPG. Run from repo root.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W, H = 1080, 1350
I = '/usr/share/fonts/opentype/inter/'
def bold(s): return ImageFont.truetype(I + 'Inter-ExtraBold.otf', s)
def semi(s): return ImageFont.truetype(I + 'Inter-SemiBold.otf', s)
def reg(s): return ImageFont.truetype(I + 'Inter-Regular.otf', s)
NAVY, YEL = (20, 33, 61), (255, 204, 0)
img = Image.new('RGB', (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(18 + 14 * t), int(30 + 12 * t), int(62 + 10 * t)))
def center(text, y, font, fill='white', x0=0, x1=W):
    w = d.textlength(text, font=font); d.text((x0 + (x1 - x0 - w) / 2, y), text, font=font, fill=fill)
# top ask banner (whole time)
d.rounded_rectangle([40, 36, W - 40, 186], 28, fill=YEL)
center('BE A LIVING KIDNEY DONOR', 58, bold(54), NAVY)
center('saveonepersonnow.org/become-a-donor', 126, semi(42), NAVY)
center('PERSON OF THE WEEK', 222, bold(78), YEL)
center('Both need a living kidney donor', 322, reg(36), (215, 222, 240))
pw, ph, top = 440, 490, 390
xs = [W // 2 - pw - 30, W // 2 + 30]
photos = ['public/images/urgent/william.jpg', 'public/images/urgent/justin-lepri.jpg']
for x, f in zip(xs, photos):
    glow = Image.new('RGBA', (pw + 80, ph + 80), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle([30, 30, pw + 50, ph + 50], 36, fill=(255, 255, 255, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(14)); img.paste(glow, (x - 40, top - 40), glow)
    d.rounded_rectangle([x - 8, top - 8, x + pw + 8, top + ph + 8], 34, fill='white')
    p = ImageOps.fit(Image.open(f).convert('RGB'), (pw, ph), Image.LANCZOS, centering=(0.5, 0.25))
    m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw, ph], 28, fill=255)
    img.paste(p, (x, top), m)
info = [('#1  William, 3', 'Needs a type O donor', 'saveonepersonnow.org', '/help-william'),
        ('#2  Justin, 19', 'Needs a type A or O donor', 'saveonepersonnow.org', '/urgent-requests/justin-lepri')]
for x, (n, l1, u1, u2) in zip(xs, info):
    y = top + ph + 30
    center(n, y, bold(46), 'white', x, x + pw)
    center(l1, y + 62, reg(32), (215, 222, 240), x, x + pw)
    center(u1, y + 108, semi(28), YEL, x, x + pw)
    center(u2, y + 144, semi(28), YEL, x, x + pw)
center('Not a match? You can still help. Or share with 3 people.', 1132, semi(36))
center('One share could reach the right person.', 1185, reg(32), (200, 208, 230))
center('Saveonepersonnow.org', 1255, bold(50), YEL)
img.save('public/social/2026-12-28/person-of-the-week-william-justin.jpg', quality=92)
print('ok')
