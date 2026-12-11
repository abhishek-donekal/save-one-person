# Friday Dec 11: share-ask for Mason Burke (Person of the Week) + living-donation fact. 1080x1350 JPG. Run from repo root.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W, H = 1080, 1350
I = '/usr/share/fonts/opentype/inter/'
def bold(s): return ImageFont.truetype(I + 'Inter-ExtraBold.otf', s)
def semi(s): return ImageFont.truetype(I + 'Inter-SemiBold.otf', s)
def reg(s): return ImageFont.truetype(I + 'Inter-Regular.otf', s)
NAVY, YEL, SOFT = (20, 33, 61), (255, 204, 0), (215, 222, 240)
img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H; d.line([(0, y), (W, y)], fill=(int(18 + 14 * t), int(30 + 12 * t), int(62 + 10 * t)))
def center(text, y, font, fill='white'):
    w = d.textlength(text, font=font); d.text(((W - w) / 2, y), text, font=font, fill=fill)
d.rounded_rectangle([40, 36, W - 40, 176], 28, fill=YEL)
center("YOU DON'T HAVE TO BE THE MATCH", 56, bold(48), NAVY)
center('Share Mason\'s story with 3 people', 118, semi(38), NAVY)
pw, ph, top = 560, 560, 220
x = (W - pw) // 2
glow = Image.new('RGBA', (pw + 80, ph + 80), (0, 0, 0, 0))
ImageDraw.Draw(glow).rounded_rectangle([30, 30, pw + 50, ph + 50], 40, fill=(255, 255, 255, 120))
glow = glow.filter(ImageFilter.GaussianBlur(14)); img.paste(glow, (x - 40, top - 40), glow)
d.rounded_rectangle([x - 8, top - 8, x + pw + 8, top + ph + 8], 38, fill='white')
p = ImageOps.fit(Image.open('public/images/urgent/mason-burke.jpg').convert('RGB'), (pw, ph), Image.LANCZOS, centering=(0.5, 0.3))
m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw, ph], 32, fill=255)
img.paste(p, (x, top), m)
center('Mason, 2  ·  Las Vegas', 808, bold(54))
center('Stage 4 kidney disease. He needs a living kidney donor.', 878, reg(32), SOFT)
d.rounded_rectangle([70, 940, W - 70, 1150], 24, outline=YEL, width=4)
center('DID YOU KNOW?', 960, bold(36), YEL)
center('Starting the screening does not', 1014, semi(36))
center('commit you to donating.', 1058, semi(36))
center('Not a match? A paired exchange can still help.', 1106, reg(29), SOFT)
center('saveonepersonnow.org/mason', 1180, semi(40), YEL)
center('Saveonepersonnow.org', 1252, bold(52), YEL)
img.save('public/social/2026-12-11/share-mason-story.jpg', quality=92)
print('ok')
