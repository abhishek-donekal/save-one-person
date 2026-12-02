import json,html
P=[
 # key, name, org, to, hello, hook, gains_extra, method
 ("klug","Chris Klug","the Chris Klug Foundation","info@chrisklugfoundation.org","Hi Chris Klug Foundation team,",
  "Chris is living proof of what a transplant makes possible, and your team inspires people to say yes to donation every day.","CKF's donation message reaching a new audience through TV newsrooms","email"),
 ("maestro","Marc Anthony","the Maestro Cares Foundation","info@maestrocares.org","Hi Maestro Cares team,",
  "Maestro Cares has already supported children with kidney disease, and Marc's voice reaches millions of families across the U.S. and Latin America.","A heart-led story your community will share, in English or Spanish","email"),
 ("bstrong","Bethenny Frankel","BStrong / Global Empowerment Mission","info@globalempowermentmission.org","Hi BStrong and GEM team,",
  "Bethenny has shown how fast one person's voice can move help to people in crisis. Walker's family is in a crisis right now.","A fast, no-cost way for BStrong's followers to make a difference","email"),
 ("jkl","Matthew McConaughey","the just keep livin Foundation","jklfoundation@jklivin.net","Hi just keep livin Foundation team,",
  "\"Just keep livin\" is exactly what Walker's family is fighting for.","A real-life \"just keep livin\" story for your community","email"),
 ("seacrest","Ryan Seacrest","the Ryan Seacrest Foundation","web form: https://www.ryanseacrestfoundation.org/contact-us","Hi Ryan Seacrest Foundation team,",
  "Seacrest Studios brings the power of media into children's hospitals. We use the media to help children like Walker get out of them.","A media-for-good story that fits Seacrest Studios perfectly","form"),
 ("tebow","Tim Tebow","Tim Tebow (via timtebow.com)","web form: https://www.timtebow.com","Hi Tim Tebow team,",
  "Tim's W15H program brings faith, hope and love to children with life-threatening illnesses. Walker is one of those children.","Faith, hope and love in action for one child","form"),
 ("harvey","Steve Harvey","the Steve & Marjorie Harvey Foundation","web form: https://theharveyfoundation.org/contact","Hi Steve & Marjorie Harvey Foundation team,",
  "Steve's audience trusts him, and one share from him could bring Walker's living kidney donor forward.","A family-first story Steve's audience will care about","form"),
]
DM=[("Sean Elliott","NBA champion whose brother Noel gave him a kidney"),("Francia Raísa","gave her friend Selena Gomez a kidney"),
 ("Sarah Hyland","has had two kidney transplants, from her father and her brother"),("Everson Walls","gave his Cowboys teammate Ron Springs a kidney"),
 ("Nick Cannon","lives with lupus nephritis after kidney failure in 2012"),("Robin Roberts","received a bone marrow transplant from her sister"),
 ("Dan Marino","South Florida hero and champion for kids"),("Shaquille O'Neal","Shaq-A-Claus for kids every Christmas"),
 ("Kevin Hart","Help From The Hart"),("Jon Bon Jovi","JBJ Soul Foundation"),("Jimmy Kimmel","dad who spoke out for children's care after his son's heart surgery"),
 ("Dick Vitale","champion for children with cancer")]
LOGO='<p style="margin:0 0 16px 0"><a href="https://www.saveonepersonnow.org"><img src="cid:att0" width="220" alt="Save One Person" style="display:block;border:0;width:220px;height:auto"></a></p>'
PRESS='''<div style="margin-top:20px;border-top:1px solid #ddd;padding-top:10px;font-size:13px;color:#555;line-height:1.6"><b>In the media</b><br>▶ <a href="https://www.saveonepersonnow.org/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon">FOX 5 Good Day New York: our Save One Alert for mom Elaine DeLeon</a><br>▶ <a href="https://www.saveonepersonnow.org/media/tony-robbins-podcast-features-founder-of-save-one-person-the-gift-of-g">The Tony Robbins Podcast: “The Gift of Gratitude”</a><br>▶ <a href="https://www.saveonepersonnow.org/media/nycs-top-50-heroes-1010-wins-features-lauren-finkelstein">1010 WINS: NYC’s Top 50 Heroes, Lauren Finkelstein</a><br><a href="https://www.saveonepersonnow.org/media">See all media</a></div>'''
def body(name,org,hello,hook,gain):
    return [hello,
 f"{hook}",
 "I'm Lauren Finkelstein, founder of Save One Person, a 501(c)(3) nonprofit that uses TV, radio and the news to help people find living kidney donors and medical miracles. Our Save One Person Alerts have run on PIX11, FOX 5 and 1010 WINS, and one PIX11 story led a complete stranger to give Torrey Greene a kidney.",
 f"<b>Right now we're trying to save Walker Danek.</b> Walker is 19 months old, from East Longmeadow, Massachusetts. He has stage 4 kidney disease and may need a transplant before his second birthday. He needs a living kidney donor, and any blood type can help through a paired exchange.",
 f"<b>Our ask for {name}: just 20 seconds.</b> Would {name} share Walker's 30-second Save One Person Alert with fans, or record a quick phone video saying: \"Walker Danek is 19 months old and needs a living kidney donor. Any blood type can help. Be the Miracle: saveonepersonnow.org/walker\"? There is no money ask. We only need people to see Walker.",
 ("GAINS",[gain,"Credit in our Save One Person Alert newsletter, on our website and on all our social channels","A story fans love: a baby, a family and a real chance at a miracle","We handle everything: the video, the caption and the link"]),
 "Walker's story: <a href=\"https://www.saveonepersonnow.org/walker\">saveonepersonnow.org/walker</a>",
 f"If {org} can't help, just reply \"no thanks\" and you won't hear from us again."]
def html_of(p):
    k,name,org,to,hello,hook,gain,m=p
    out=['<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">',LOGO]
    for b in body(name,org,hello,hook,gain):
        if isinstance(b,tuple):
            out.append(f'<p style="margin:0 0 6px 0"><b>What {html.escape(org)} gains</b></p><ul style="margin:0 0 14px 0">'+''.join(f'<li>{html.escape(x)}</li>' for x in b[1])+'</ul>')
        else: out.append(f'<p style="margin:0 0 14px 0">{b}</p>')
    out.append('<p style="margin:0 0 14px 0">With gratitude,<br><b>Lauren Finkelstein</b><br>Founder, Save One Person<br>917-572-6385 · <a href="mailto:Save1Person@aol.com">Save1Person@aol.com</a><br><a href="https://www.saveonepersonnow.org">saveonepersonnow.org</a></p>')
    out.append(PRESS+'</div>');return ''.join(out)
import re
def text_of(p):
    k,name,org,to,hello,hook,gain,m=p; t=[]
    for b in body(name,org,hello,hook,gain):
        if isinstance(b,tuple): t.append(f"What {org} gains:\n"+"\n".join("- "+x for x in b[1]))
        else: t.append(re.sub('<[^>]+>','',b).replace('&amp;','&'))
    t.append("With gratitude,\nLauren Finkelstein\nFounder, Save One Person\n917-572-6385 | Save1Person@aol.com\nsaveonepersonnow.org")
    t.append("In the media\nFOX 5 Good Day New York: our Save One Alert for mom Elaine DeLeon: https://www.saveonepersonnow.org/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon\nThe Tony Robbins Podcast, \"The Gift of Gratitude\": https://www.saveonepersonnow.org/media/tony-robbins-podcast-features-founder-of-save-one-person-the-gift-of-g\n1010 WINS: NYC's Top 50 Heroes, Lauren Finkelstein: https://www.saveonepersonnow.org/media/nycs-top-50-heroes-1010-wins-features-lauren-finkelstein")
    return "\n\n".join(t)
res=[]
for p in P:
    subj=f"20 seconds from {p[1]} could save 19-month-old Walker"
    res.append(dict(key=p[0],name=p[1],to=p[3],method=p[7],subject=subj,html=html_of(p),text=text_of(p)))
json.dump(res,open('pitches.json','w'),indent=1)
dm=[]
for n,why in DM:
    dm.append(f"### {n} ({why})\nHi {n.split()[0]}! I'm Lauren Finkelstein, founder of Save One Person. We use the news to help people find living kidney donors (PIX11, FOX 5, 1010 WINS). Walker Danek is 19 months old with stage 4 kidney disease and needs a living kidney donor. Any blood type can help. Would you share his 30-second Save One Person Alert or record 20 seconds for him? No money ask, just eyes on Walker. Be the Miracle: saveonepersonnow.org/walker 🙏💙")
open('dm-texts.md','w').write("# Celebrity DM texts (Instagram), Walker Danek, Dec 2 2026\nSend from Lauren's own Instagram. Each under 500 characters.\n\n"+"\n\n".join(dm)+"\n")
print(res[0]['text'])
