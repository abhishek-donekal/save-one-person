# Friday rotation (b): Lauren's two books, 1080x1350 JPG. Run from repo root.
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
P = '/usr/share/fonts/truetype/google-fonts/'
def bold(s): return ImageFont.truetype(P + 'Poppins-Bold.ttf', s)
def reg(s): return ImageFont.truetype(P + 'Poppins-Regular.ttf', s)

img = Image.new('RGB', (W, H))
d = ImageDraw.Draw(img)
for y in range(H):  # navy -> plum gradient
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(20 + 45 * t), int(33 + 2 * t), int(61 + 25 * t)))

def center(text, y, font, fill='white', x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text((x0 + (x1 - x0 - w) / 2, y), text, font=font, fill=fill)

center('Looking for a gift', 60, bold(76))
center('that gives hope?', 150, bold(76), '#ffd166')
center("Two books by Lauren Finkelstein", 262, reg(40), '#e8e8f0')

covers = [('public/newsletter/book-is-there-a-god.jpg', 'Is There a God?'),
          ('public/newsletter/book-how-to-create-a-miracle.jpg', 'How to Create a Miracle')]
cw = 400
ch = int(cw * 560 / 363)
top = 350
xs = [W // 2 - cw - 35, W // 2 + 35]
for x, (f, title) in zip(xs, covers):
    sh = Image.new('RGBA', (cw + 80, ch + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([40, 48, cw + 40, ch + 48], fill=(0, 0, 0, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    img.paste(sh, (x - 40, top - 40), sh)
    img.paste(Image.open(f).convert('RGB').resize((cw, ch), Image.LANCZOS), (x, top))
    center(title, top + ch + 22, bold(31), 'white', x, x + cw)

center('Available on Amazon', top + ch + 82, reg(34), '#ffd166')

# bottom band with the web address
d.rectangle([0, H - 130, W, H], fill='#ffd166')
center('Saveonepersonnow.org', H - 112, bold(62), '#14213d')

img.save('public/social/2026-12-04/lauren-books.jpg', quality=92)
print('saved', top + ch + 82)
