from PIL import Image, ImageDraw, ImageFont
import os
EB="/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"; B="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; EB=EB if os.path.exists(EB) else B
M="/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"; M=M if os.path.exists(M) else B
F=lambda s,f=EB: ImageFont.truetype(f,s)
NAVY=(14,29,68); RED=(213,32,39); YEL=(255,204,0); W=(255,255,255)
def ct(d,y,t,f,c,st=0):
    w=d.textlength(t,font=f); d.text(((1080-w)/2,y),t,font=f,fill=c,stroke_width=st,stroke_fill=(0,0,0))
# frame overlay: alert pill top, url bottom, dramatization label
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle([190,70,890,160],radius=45,fill=RED); ct(d,84,"SAVE ONE PERSON ALERT",F(48),W)
for i in range(80): d.rectangle([0,1760+i,1080,1761+i],fill=(0,0,0,int(170*i/80)))
d.rectangle([0,1840,1080,1920],fill=(0,0,0,170)); ct(d,1846,"saveonepersonnow.org",F(46),W)
d.text((24,1782),"Dramatization",font=F(26,M),fill=(255,255,255,200))
im.save('frame.png')
caps=[("Life gives you TWO","of a lot of things..."),("2 socks.",""),("1 vanishes in the dryer.","FOREVER."),("2 earrings.",""),("1 lives under","the couch now."),("2 earbuds.",""),("You know how","that ends."),("But 2 KIDNEYS?",""),("You only","need 1!"),("Your spare could","SAVE A LIFE.")]
for i,(a,b) in enumerate(caps):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    big=F(112 if len(a)<=14 else 92)
    y=1330 if b else 1420
    ct(d,y,a,big,W,8)
    if b: ct(d,y+big.size+20,b,F(112 if len(b)<=14 else 96),YEL,8)
    im.save(f'cap{i}.png')
# ask card
im=Image.new('RGB',(1080,1920),NAVY); d=ImageDraw.Draw(im)
d.rounded_rectangle([190,70,890,160],radius=45,fill=RED); ct(d,84,"SAVE ONE PERSON ALERT",F(48),W)
y=330
for t,f,c in [("Want to be a",F(84),W),("living KIDNEY",F(104),YEL),("or LIVER donor?",F(96),YEL)]: ct(d,y,t,f,c); y+=f.size+34
y+=70; ct(d,y,"Sign up in 2 minutes",F(76),W); y+=150
d.rounded_rectangle([60,y,1020,y+150],radius=75,fill=RED); ct(d,y+38,"saveonepersonnow.org",F(64),W)
y+=250; ct(d,y,"Signing up never commits you.",F(54,M),W)
im.save('ask.png')
im=Image.new('RGB',(1080,1920),W); d=ImageDraw.Draw(im)
lg=Image.open('../logo-email.png').convert('RGBA'); r=760/lg.width; lg=lg.resize((760,int(lg.height*r))); im.paste(lg,(160,220),lg)
y=220+lg.height+120
ct(d,y,"Enough talk.",F(104),NAVY); y+=150; ct(d,y,"Let's save one.",F(104),RED); y+=210
d.rounded_rectangle([60,y,1020,y+160],radius=80,fill=NAVY); ct(d,y+42,"saveonepersonnow.org",F(66),W); y+=220
ct(d,y,"Be a living donor. Sign up today.",F(48,M),NAVY)
im.save('end.png')
