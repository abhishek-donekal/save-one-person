from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import os
B="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; EB="/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"; EB=EB if os.path.exists(EB) else B
R_="/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"; R_=R_ if os.path.exists(R_) else B
F=lambda s,b=True: ImageFont.truetype(EB if b else R_,s)
NAVY=(14,29,68); RED=(213,32,39); YEL=(255,204,0); W=(255,255,255)
def ct(d,y,t,f,c,st=0,sf=(0,0,0)):
    w=d.textlength(t,font=f); d.text(((1080-w)/2,y),t,font=f,fill=c,stroke_width=st,stroke_fill=sf)
def alert(d,y=0):
    d.rectangle([0,y,1080,y+150],fill=RED); ct(d,y+38,"SAVE ONE PERSON ALERT",F(62),W)
def urlbar(d,t="saveonepersonnow.org"):
    d.rectangle([0,1790,1080,1920],fill=(0,0,0)); ct(d,1815,t,F(60),W)
def photo_bg(p):
    im=ImageOps.fit(Image.open(p).convert('RGB'),(1080,1920),centering=(0.5,0.4)).filter(ImageFilter.GaussianBlur(30))
    return Image.blend(im,Image.new('RGB',im.size,NAVY),0.55)
def framed(im,p,y,h=780,c=(0.5,0.35)):
    ph=ImageOps.fit(Image.open(p).convert('RGB'),(960,h),centering=c)
    ImageDraw.Draw(im).rectangle([50,y-10,1030,y+h+10],fill=W); im.paste(ph,(60,y))
# 1 hook: photo of Stuart & Regina, big hook text
im=photo_bg('stuart.jpg'); d=ImageDraw.Draw(im); alert(d)
framed(im,'stuart.jpg',720,820)
ct(d,230,"You have",F(110),W,5); ct(d,360,"2 kidneys.",F(130),YEL,6); ct(d,525,"You only need 1.",F(96),W,5)
urlbar(d); im.save('c1.png')
# 2 Stuart
im=photo_bg('stuart.jpg'); d=ImageDraw.Draw(im); alert(d)
framed(im,'stuart.jpg',220,820)
y=1090
for t,f,c in [("Stuart Zimmer's story",F(64),W),("aired on the radio.",F(64),W),("A stranger, Regina Grebb,",F(58),YEL),("gave him her kidney.",F(70),YEL)]:
    ct(d,y,t,f,c,3); y+=f.size+26
urlbar(d); im.save('c2.png')
# 3 Hodaya
im=photo_bg('hodaya.jpg'); d=ImageDraw.Draw(im); alert(d)
framed(im,'hodaya.jpg',220,820,(0.6,0.4))
y=1090
for t,f,c in [("A mother in London",F(64),W),("read our alert.",F(64),W),("She saved Hodaya Amran,",F(60),YEL),("10, in Israel.",F(70),YEL)]:
    ct(d,y,t,f,c,3); y+=f.size+26
urlbar(d); im.save('c3.png')
# 4 ask
im=Image.new('RGB',(1080,1920),NAVY); d=ImageDraw.Draw(im); alert(d)
y=330
for t,f,c in [("Want to be a",F(84),W),("living KIDNEY",F(104),YEL),("or LIVER donor?",F(96),YEL)]:
    ct(d,y,t,f,c); y+=f.size+34
y+=60; ct(d,y,"Sign up in 2 minutes",F(76),W); y+=150
d.rounded_rectangle([60,y,1020,y+150],radius=75,fill=RED); ct(d,y+38,"saveonepersonnow.org",F(64),W)
y+=260
for t in ["Testing is free & confidential.","Signing up never commits you."]:
    ct(d,y,t,F(52,False),W); y+=86
im.save('c4.png')
# 4b emphasis (testing line highlighted)
im2=im.copy(); d=ImageDraw.Draw(im2); yy=y-172
d.rectangle([40,yy-14,1040,yy+172-14],fill=(30,58,120))
for i,t in enumerate(["Testing is free & confidential.","Signing up never commits you."]):
    ct(d,yy+i*86,t,F(52),YEL)
im2.save('c4b.png')
# 5 end
im=Image.new('RGB',(1080,1920),W); d=ImageDraw.Draw(im)
lg=Image.open('logo.png').convert('RGBA'); r=760/lg.width; lg=lg.resize((760,int(lg.height*r))); im.paste(lg,(160,200),lg)
y=200+lg.height+110
ct(d,y,"Enough talk.",F(104),NAVY); y+=150; ct(d,y,"Let's save one.",F(104),RED); y+=210
d.rounded_rectangle([60,y,1020,y+160],radius=80,fill=NAVY); ct(d,y+42,"saveonepersonnow.org",F(66),W); y+=220
ct(d,y,"Be a living donor. Sign up today.",F(48,False),NAVY)
im.save('c5.png')
