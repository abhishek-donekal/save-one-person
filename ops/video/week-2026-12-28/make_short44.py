"""Hook-first re-cut of archive Short #44 "Health and Wellness in Israel" (week of 2026-12-28).
Approved HH style (like short-52-hh): 1080x1920, blurred fill, title area on top only, nothing at the bottom.
Segment 27.8-48.6 s of short-44.mp4 (the 'people come for different reasons... healthy, sick, diabetes...
this beautiful view to relax' part), then a SUBSCRIBE end card with the web address (YouTube version).
Usage: python3 make_short44.py OUTDIR
"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
SRC = f"{REPO}/public/social/shorts/short-44.mp4"
LOGO = f"{REPO}/public/images/save-one-person-heart-logo.png"
OUT = os.path.abspath(sys.argv[1])
os.makedirs(OUT, exist_ok=True)
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
POPL = "/usr/share/fonts/truetype/google-fonts/Poppins-Light.ttf"
NAVY = (14, 29, 69); GOLD = (255, 204, 0); WHITE = (255, 255, 255)
W, H = 1080, 1920
T0, T1 = 27.8, 48.6


def centered(d, y, text, font, fill, stroke=6):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def overlay(name, lines):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # url pill
    f = ImageFont.truetype(POP, 30)
    t = "saveonepersonnow.org"; tw = d.textlength(t, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 22, 28, (W + tw) / 2 + 22, 80), 26, fill=(0, 0, 0, 170))
    d.text(((W - tw) / 2, 34), t, font=f, fill=WHITE)
    y = 110
    for text, size, color in lines:
        fnt = ImageFont.truetype(POP if size > 40 else POP, size)
        centered(d, y, text, fnt, color, stroke=7 if size > 40 else 4)
        y += int(size * 1.12)
    im.save(f"{OUT}/{name}.png")


overlay("ov_hook", [("WOULD YOU SPEND", 86, WHITE), ("A WEEK AT A", 86, WHITE), ("HEALTH FARM?", 96, GOLD)])
overlay("ov_title", [("HEALTH HACK", 112, GOLD), ("From the Save One Person Archive", 40, WHITE)])
overlay("ov_place", [("HEALTH & WELLNESS", 80, WHITE), ("IN ISRAEL", 92, GOLD)])
overlay("ov_url", [])

# end card (SUBSCRIBE, web address always on the end page)
ec = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(ec)
logo = Image.open(LOGO).convert("RGBA"); logo = logo.resize((760, 380))
pad = Image.new("RGBA", (820, 420), (255, 255, 255, 255)); ec.paste(pad, (130, 170), pad)
ec.paste(logo, (160, 190), logo)
centered(d, 700, "SUBSCRIBE", ImageFont.truetype(POP, 150), GOLD, 0)
for i, l in enumerate(["Using the media to find", "living donors &", "medical miracles"]):
    centered(d, 900 + i * 82, l, ImageFont.truetype(POP, 66), WHITE, 0)
centered(d, 1210, "Saveonepersonnow.org", ImageFont.truetype(POP, 76), GOLD, 0)
centered(d, 1330, "Creating miracles through the media,", ImageFont.truetype(POPL, 44), WHITE, 0)
centered(d, 1390, "one story at a time", ImageFont.truetype(POPL, 44), WHITE, 0)
ec.save(f"{OUT}/endcard-subscribe.png")

dur = T1 - T0
# source band: y 428-825 of the 720x1280 old layout; centre crop 470 wide around the speaker
fc = (
    f"[0:v]trim={T0}:{T1},setpts=PTS-STARTPTS,split[s1][s2];[s1]crop=470:350:125:475[a];[s2]crop=470:220:125:475[b];"
    "[a]scale=1080:-2[fg];"
    "[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.12[bg];"
    "[bg][fg]overlay=0:(H-h)/2+40[base];"
    "[base][1:v]overlay=0:0:enable='lt(t,2.2)'[v1];"
    "[v1][2:v]overlay=0:0:enable='between(t,2.2,5.5)'[v2];"
    "[v2][3:v]overlay=0:0:enable='between(t,5.5,9.0)'[v3];"
    f"[v3][4:v]overlay=0:0:enable='gte(t,9.0)',format=yuv420p,fps=30[v];"
    f"[0:a]atrim={T0}:{T1},asetpts=PTS-STARTPTS,afade=t=out:st={dur-0.4}:d=0.4,aresample=48000[a0]"
)
main = f"{OUT}/main.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC,
                "-loop", "1", "-i", f"{OUT}/ov_hook.png", "-loop", "1", "-i", f"{OUT}/ov_title.png",
                "-loop", "1", "-i", f"{OUT}/ov_place.png", "-loop", "1", "-i", f"{OUT}/ov_url.png",
                "-filter_complex", fc, "-map", "[v]", "-map", "[a0]", "-t", f"{dur}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", main], check=True)
end = f"{OUT}/end.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{OUT}/endcard-subscribe.png",
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2.8", "-vf", "format=yuv420p,fps=30",
                "-c:v", "libx264", "-preset", "veryfast", "-c:a", "aac", "-ac", "2", end], check=True)
with open(f"{OUT}/list.txt", "w") as f:
    f.write(f"file '{main}'\nfile '{end}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt",
                "-c", "copy", "-movflags", "+faststart", f"{OUT}/short-44-hh-youtube.mp4"], check=True)
print("done", f"{OUT}/short-44-hh-youtube.mp4")
