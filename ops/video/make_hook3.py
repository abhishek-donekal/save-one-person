# Hook-first archive Short with big burned-in captions (week batches, Dec 2026).
# v3 (week of Dec 14): ends with the Dec 11 approved endings (FOLLOW card for FB/IG/TikTok,
# 'Tap Subscribe below' + SUBSCRIBE card for YouTube) taken from public/social/sub-dec11/lemon-*.mp4.
# python3 make_hook3.py config.json
# config: {"src": "...short-NN.mp4", "out": "...mp4", "yt_out": "...mp4" (optional, adds SUBSCRIBE card),
#          "box": [x,y,w,h]  (live-video area inside the archive Short; leave out its old caption strip),
#          "title": ["HEALTH", "HACK"]  (line 1 white, line 2 gold; ["HEALTH","HACK"] reuses title.png),
#          "segs": [[a,b], ...]  (source seconds, hook first),
#          "caps": [[a,b,"text"], ...]  (source seconds; split into 2-4 word chunks)}
# Layout 720x1280: bold title on top, clip filling the width, big white captions (no boxes),
# "From the Save One Person Archive" at the bottom, 2 s Saveonepersonnow.org end card.
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
cfg = json.load(open(sys.argv[1]))
tmp = tempfile.mkdtemp()
W, H = 720, 1280
VT, VB = 236, 1176
PBI = '/usr/share/fonts/truetype/google-fonts/Poppins-BoldItalic.ttf'
PB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
NAVY, GOLD = (11, 31, 63), (246, 196, 0)
LOGO = os.path.join(ROOT, 'ops', 'email', 'save-one-person-heart-logo.png')


def run(a):
    subprocess.run(a, check=True)


def title_png():
    t = cfg.get('title', ['HEALTH', 'HACK'])
    if t == ['HEALTH', 'HACK']:
        return os.path.join(HERE, 'title.png')
    im = Image.new('RGBA', (W, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(PBI, 74)
    glow = Image.new('RGBA', im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    lines = [(t[0], (255, 255, 255), 40), (t[1], GOLD, 128)]
    for txt, col, y in lines:
        x = (W - d.textlength(txt, font=f)) / 2 + (20 if col == GOLD else -10)
        g.text((x, y), txt, font=f, fill=(0, 0, 0, 230), stroke_width=14, stroke_fill=(0, 0, 0, 230))
    glow = glow.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(glow)
    for txt, col, y in lines:
        x = (W - d.textlength(txt, font=f)) / 2 + (20 if col == GOLD else -10)
        d.text((x, y), txt, font=f, fill=col, stroke_width=5, stroke_fill=NAVY)
    lg = Image.open(LOGO).convert('RGBA'); lg.thumbnail((70, 70))
    x2 = (W - d.textlength(t[1], font=f)) / 2 + 20
    im.alpha_composite(lg, (int(x2 - 90), 150))
    p = os.path.join(tmp, 'title.png'); im.save(p); return p


def chunks(text, n=3):
    words = text.split(); out = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= n or (len(' '.join(cur)) > 14 and len(cur) >= 2) or w[-1] in '.,?!:;':
            out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur))
    return out


def cap_png(text, i):
    im = Image.new('RGBA', (W, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    size = 68
    while True:
        f = ImageFont.truetype(PB, size)
        words, lines, cur = text.split(), [], ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) <= 640: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
        if len(lines) <= 2 or size <= 50: break
        size -= 4
    y = 120 - len(lines) * size * 0.62
    for ln in lines:
        x = (W - d.textlength(ln, font=f)) / 2
        d.text((x, y), ln, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
        y += size * 1.18
    p = os.path.join(tmp, f'cap{i}.png'); im.save(p); return p


# expand captions into timed chunks (source time), spread by character count
timed = []
for a, b, text in cfg['caps']:
    cs = chunks(text); tot = sum(len(c) + 2 for c in cs); t = a
    for c in cs:
        d_ = (b - a) * (len(c) + 2) / tot; timed.append((t, t + d_, c)); t += d_
for i, (a, b, c) in enumerate(timed):
    timed[i] = (a, b, c, cap_png(c.upper() if cfg.get('upper') else c, i))

TITLE, BOTTOM = title_png(), os.path.join(HERE, 'bottom.png')
x, y, w, h = cfg['box']
land = w > h
parts = []
for si, (a, b) in enumerate(cfg['segs']):
    p = os.path.join(tmp, f'p{si}.mp4'); dur = b - a
    if land:
        cw = int(w * 0.62) // 2 * 2; cx = x + (w - cw) // 2
        crop = f"crop={cw}:{h // 2 * 2}:{cx}:{y}"; fg = "scale=720:-2"
    else:
        crop = f"crop={w // 2 * 2}:{h // 2 * 2}:{x}:{y}"; fg = f"scale=720:-2,crop=720:'min(ih,{VB - VT})':0:0"
    ins = ['-ss', f'{a:.3f}', '-t', f'{dur:.3f}', '-i', cfg['src'], '-i', TITLE, '-i', BOTTOM]
    fc = (f"[0:v]{crop},split[a][b];"
          f"[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=28:2,eq=brightness=-0.25[bg];"
          f"[b]{fg}[fg];[bg][fg]overlay=0:{VT}+({VB - VT}-h)/2[v0];[v0][1:v]overlay=0:-14[v1];[v1][2:v]overlay=0:1190[v2]")
    last, k = 'v2', 3
    for (ca, cb, c, png) in timed:
        s, e = max(ca, a) - a, min(cb, b) - a
        if e - s < 0.08: continue
        ins += ['-i', png]
        fc += f";[{last}][{k}:v]overlay=0:880:enable='between(t,{s:.2f},{e:.2f})'[c{k}]"; last = f'c{k}'; k += 1
    fc += f";[{last}]fps=30,format=yuv420p[vo];[0:a]afade=t=in:d=0.05,afade=t=out:st={dur - 0.08:.2f}:d=0.08[ao]"
    run(['ffmpeg', '-loglevel', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[vo]', '-map', '[ao]',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '128k', p])
    parts.append(p)

def tail(src, out, start=22.967):
    run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{start}', '-i', src, '-vf', 'scale=720:1280,fps=30,format=yuv420p',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '128k', out])


def concat(files, out):
    lst = os.path.join(tmp, os.path.basename(out) + '.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in files))
    run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out])
    print(out, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())

fol = os.path.join(tmp, 'follow.mp4'); tail(os.path.join(ROOT, 'public/social/sub-dec11/lemon-follow.mp4'), fol)
concat(parts + [fol], cfg['out'])
if cfg.get('yt_out'):
    yt = os.path.join(tmp, 'yt.mp4'); tail(os.path.join(ROOT, 'public/social/sub-dec11/lemon-yt.mp4'), yt)
    concat(parts + [yt], cfg['yt_out'])
