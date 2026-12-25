from PIL import Image, ImageDraw, ImageFont
import os
EB="/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"; B="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; EB=EB if os.path.exists(EB) else B
M="/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"; M=M if os.path.exists(M) else B
F=lambda s,f=EB: ImageFont.truetype(f,s)
NAVY=(14,29,68); RED=(213,32,39); YEL=(255,204,0); W=(255,255,255)
def ct(d,y,t,f,c,st=0):
    w=d.textlength(t,font=f); d.text(((1080-w)/2,y),t,font=f,fill=c,stroke_width=st,stroke_fill=(0,0,0))
def pill(d): d.rounded_rectangle([190,70,890,160],radius=45,fill=RED); ct(d,84,"SAVE ONE PERSON ALERT",F(48),W)
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); pill(d)
for i in range(80): d.rectangle([0,1760+i,1080,1761+i],fill=(0,0,0,int(170*i/80)))
d.rectangle([0,1840,1080,1920],fill=(0,0,0,170)); ct(d,1846,"saveoneperson.org",F(46),W)
d.text((24,1782),"Dramatization",font=F(26,M),fill=(255,255,255,200)); im.save('frame.png')
def cap(name,lines):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); y=1250
    for t,s,c in lines: ct(d,y,t,F(s),c,9); y+=s+22
    im.save(name)
cap('c0.png',[("TOP 3 EXCUSES",120,YEL),("for not being",84,W),("a living donor",84,W)])
for k,(n,q) in enumerate([("#3",[("\"I'm too busy.\"",96,W)]),("#2",[("\"I'm scared",100,W),("of needles.\"",100,W)]),("#1",[("\"I don't even know",84,W),("where my kidneys are.\"",76,W)])]):
    cap(f'n{k}a.png',[(n,220,YEL)]); cap(f'n{k}b.png',[(n,160,YEL)]+q)
def card(name,step):
    im=Image.new('RGB',(1080,1920),NAVY); d=ImageDraw.Draw(im); pill(d)
    ct(d,420,"GOOD NEWS!",F(130),YEL)
    if step: ct(d,700,"Signing up takes",F(84),W); ct(d,810,"2 minutes",F(120),W); ct(d,1010,"and never commits you.",F(64,M),W)
    im.save(name)
card('g0.png',0); card('g1.png',1)
for step in range(2):
    im=Image.new('RGB',(1080,1920),NAVY); d=ImageDraw.Draw(im); pill(d); y=380
    for t,f,c in [("Want to be a",F(84),W),("living KIDNEY",F(104),YEL),("or LIVER donor?",F(96),YEL)]: ct(d,y,t,f,c); y+=f.size+34
    if step:
        y+=80; ct(d,y,"Sign up at",F(76),W)
        d.rounded_rectangle([60,y+150,1020,y+300],radius=75,fill=RED); ct(d,y+184,"saveoneperson.org",F(72),W)
    im.save(f'ask{step}.png')
im=Image.new('RGB',(1080,1920),W); d=ImageDraw.Draw(im)
lg=Image.open('../logo-email.png').convert('RGBA'); r=760/lg.width; lg=lg.resize((760,int(lg.height*r))); im.paste(lg,(160,220),lg)
y=220+lg.height+120
ct(d,y,"Enough talk.",F(104),NAVY); y+=150; ct(d,y,"Let's save one.",F(104),RED); y+=210
d.rounded_rectangle([60,y,1020,y+160],radius=80,fill=NAVY); ct(d,y+38,"saveoneperson.org",F(74),W); y+=220
ct(d,y,"Be a living donor. Sign up today.",F(48,M),NAVY); im.save('end.png')
