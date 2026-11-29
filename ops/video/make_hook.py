# Hook-first Health Hack Short (Lauren's approved v8 look, Nov 2026).
# Usage: python3 make_hook.py src.mp4 out.mp4 "x,y,w,h" "a-b,c-d,..." [cover_seconds]
#   x,y,w,h : the clip box inside the old-layout archive Short (crops away old boxed banners)
#   a-b,... : segments in source seconds, played in this order (hook first)
# Output: 720x1280, HEALTH HACK title on top, "From the Save One Person Archive" at the bottom,
# the clip enlarged (source captions become ~1.6x bigger), ends with a 2 s Saveonepersonnow.org card.
import sys, subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
src, out, box, segs = sys.argv[1:5]
x, y, w, h = map(int, box.split(','))
segs = [tuple(map(float, s.split('-'))) for s in segs.split(',')]
tmp = tempfile.mkdtemp()
TITLE, BOTTOM = os.path.join(HERE, 'title.png'), os.path.join(HERE, 'bottom.png')
VT, VB = 200, 1170          # clip area top/bottom
VH = VB - VT
land = w > h
def run(a): subprocess.run(a, check=True)
parts = []
for i, (a, b) in enumerate(segs):
    p = os.path.join(tmp, f'p{i}.mp4'); d = b - a
    if land:   # landscape: keep centre 58% so captions stay in frame, fill width
        cw = int(w * 0.58) // 2 * 2; cx = x + (w - cw) // 2
        crop = f"crop={cw}:{h}:{cx}:{y}"
        fg = "scale=720:-2"; pos = f"0:{VT}+({VH}-h)/2"
    else:
        crop = f"crop={w//2*2}:{h//2*2}:{x}:{y}"
        fg = f"scale=-2:{VH}"; pos = f"(W-w)/2:{VT}"
    fc = (f"[0:v]{crop},split[a][b];"
          f"[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=28:2,eq=brightness=-0.22[bg];"
          f"[b]{fg}[fg];[bg][fg]overlay={pos}[v1];[v1][1:v]overlay=0:-12[v2];[v2][2:v]overlay=0:1188,fps=30,format=yuv420p[vo];"
          f"[0:a]afade=t=in:d=0.04,afade=t=out:st={d-0.06:.2f}:d=0.06[ao]")
    run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(a), '-t', f'{d:.3f}', '-i', src, '-i', TITLE, '-i', BOTTOM,
         '-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
         '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-b:a', '128k', p])
    parts.append(p)
# end card
card = Image.new('RGB', (720, 1280), (11, 31, 63)); dr = ImageDraw.Draw(card)
logo = Image.open(os.path.join(HERE, '..', 'email', 'save-one-person-heart-logo.png')).convert('RGBA'); logo.thumbnail((420, 420))
card.paste(logo, ((720 - logo.width) // 2, 360), logo)
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def ctext(t, yy, size, col):
    f = ImageFont.truetype(F, size); tw = dr.textlength(t, font=f); dr.text(((720 - tw) / 2, yy), t, font=f, fill=col)
ctext('Saveonepersonnow.org', 640, 50, (246, 196, 0))
ctext('Creating miracles through the media,', 740, 30, (255, 255, 255))
ctext('one story at a time', 785, 30, (255, 255, 255))
cp = os.path.join(tmp, 'card.png'); card.save(cp)
cv = os.path.join(tmp, 'card.mp4')
run(['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-t', '2', '-i', cp, '-f', 'lavfi', '-t', '2', '-i', 'anullsrc=r=44100:cl=stereo',
     '-vf', 'fps=30,format=yuv420p,fade=t=in:d=0.25', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '128k', '-shortest', cv])
parts.append(cv)
lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out])
print(out, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
