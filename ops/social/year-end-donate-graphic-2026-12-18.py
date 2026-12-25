# Friday Dec 18: year-end donation ask for Save One Person (organization). 1080x1350 JPG. Run from repo root.
from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H = 1080, 1350
I = '/usr/share/fonts/opentype/inter/'
def bold(s): return ImageFont.truetype(I + 'Inter-ExtraBold.otf', s)
def semi(s): return ImageFont.truetype(I + 'Inter-SemiBold.otf', s)
NAVY, YEL, SOFT = (20, 33, 61), (255, 204, 0), (215, 222, 240)
img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H; d.line([(0, y), (W, y)], fill=(int(18 + 14 * t), int(30 + 12 * t), int(62 + 10 * t)))
def center(text, y, font, fill='white'):
    w = d.textlength(text, font=font); assert w < W - 80, (text, w)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
d.rounded_rectangle([40, 36, W - 40, 176], 28, fill=YEL)
center('GIVE BY DECEMBER 31', 52, bold(60), NAVY)
center('saveonepersonnow.org/donate', 122, semi(38), NAVY)
center('One radio story.', 206, bold(76))
center('Hundreds of calls.', 290, bold(76), YEL)
pw, ph, top = 760, 530, 404
x = (W - pw) // 2
d.rounded_rectangle([x - 8, top - 8, x + pw + 8, top + ph + 8], 38, fill='white')
p = ImageOps.fit(Image.open('public/images/newsletter/year-end/photo-stuart.jpg').convert('RGB'), (pw, ph), Image.LANCZOS, centering=(0.5, 0.1))
m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw, ph], 32, fill=255)
img.paste(p, (x, top), m)
center('Regina heard Stuart’s story on 1010 WINS', 966, semi(40))
center('and gave him her kidney.', 1016, semi(40))
center('Your gift helps us tell the next story.', 1088, bold(46), YEL)
center('Tax-deductible  ·  501(c)(3) nonprofit', 1156, semi(32), SOFT)
center('Saveonepersonnow.org', 1230, bold(60), YEL)
img.save('public/social/2026-12-18/year-end-one-radio-story.jpg', quality=93)
