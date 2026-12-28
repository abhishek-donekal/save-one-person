"""Build the 10 Monday Dec 28, 2026 "Share the Save One Alert" letters (HTML + plain text). Featured: William Fritts."""
import html, json, os, hashlib

OUT = os.path.dirname(os.path.abspath(__file__))
STORY = "https://www.saveonepersonnow.org/urgent-requests/help-william-find-a-living-kidney-donor"
SITE = "https://www.saveonepersonnow.org"
PREVIEW = "https://www.saveonepersonnow.org/newsletter-preview.html"

INTRO = ("Save One Person is a 501(c)(3) nonprofit that uses the media to help people find a living organ donor "
         "or a medical miracle. We started in New York, and our work has been covered by PIX11, NY1, FOX 5 and "
         "1010 WINS, and I was a guest on the Tony Robbins Podcast.")
ALERT = ("Every week we publish the Save One Alert: one real person who needs a living organ donor, and exactly how "
         "anyone can help. Living donors save lives today, and often the right person steps forward simply because "
         "someone saw the story.")
BLURB = ("William Fritts is 3 years old and needs a living kidney donor. SNL and Nickelodeon star Madisyn Shipman is "
         "helping spread the word. One person reading this "
         "could be William's match. Read his story and see how to start the screening, or simply share it. "
         "The right person may be one share away.")

COMMON_GAIN_NAME = "{n}'s name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts."

LETTERS = [
    dict(key="01-wpxi", org="WPXI Channel 11 (Pittsburgh)", short="WPXI",
         to="desk@wpxi.com", source="https://www.wpxi.com/contact-us/",
         greeting="Dear WPXI news team,",
         subject="A ready-to-share story for 11 Cares viewers: a 3-year-old who needs a living kidney donor",
         why=("Through 11 Cares, WPXI already rallies Pittsburgh around real needs, from Pack the Bus to the holiday toy drive. "
              "This week's Save One Alert gives your viewers a different kind of chance to help: a 3-year-old boy named "
              "William Fritts who needs a living kidney donor. No money involved, just the right person seeing his story."),
         gains=["A strong human story with a clear call to action: viewers can act today (learn about screening or share), with no money ask.",
                COMMON_GAIN_NAME.format(n="WPXI"),
                "Ready-made material: his story, photo, link and a short script, plus a new real person every week if you'd like a recurring feature.",
                "A natural fit for 11 Cares: goodwill with Pittsburgh families who want to do something that matters.",
                "A year-end impact report showing what your audience made possible."],
         ask=("Would WPXI share William's story with your viewers, on air or on your social pages? And if it works well, "
              "we'd be glad to send you each week's Save One Alert. Here is a short version you can use as is:")),
    dict(key="02-wbrc", org="WBRC 6 News (Birmingham)", short="WBRC",
         to="newstip@wbrc.com", source="https://www.wbrc.com/2018/08/30/contact-wbrc-fox-news/",
         greeting="Dear WBRC news team,",
         subject="For Connecting Causes: living kidney donation, told through one 3-year-old",
         why=("WBRC's Connecting Causes feature puts one cause in front of Alabama every month. Living kidney donation would "
              "make a strong one for the new year, and this week's Save One Alert puts a face on it: William Fritts, "
              "3 years old, who needs a living kidney donor."),
         gains=["A cause story with something viewers can actually do, and no money ask.",
                COMMON_GAIN_NAME.format(n="WBRC"),
                "Ready-made material: his story, photo, link and a short script, plus a new real person every week if you want to keep the thread going.",
                "Goodwill with Alabama families: the chance to say WBRC viewers helped a child find his donor.",
                "A year-end impact report showing what your audience made possible."],
         ask=("Would WBRC share William's story with your viewers, in Connecting Causes, on air or on social? "
              "Here is a short version you can use as is:")),
    dict(key="03-koaa", org="KOAA News5 (Colorado Springs / Pueblo)", short="KOAA",
         to="News@koaa.com", source="https://www.koaa.com/about/contact-us",
         greeting="Dear KOAA News5 team,",
         subject="For Positively Colorado: a 3-year-old, a living kidney donor, and how viewers can help",
         why=("Positively Colorado is all about hope, perseverance and the good in your communities, and you've told medical "
              "family stories with real heart. This week's Save One Alert fits right in: 3-year-old William Fritts needs a "
              "living kidney donor, and one viewer could change everything."),
         gains=["A hopeful story with a clear way for viewers to help, and no money ask.",
                COMMON_GAIN_NAME.format(n="KOAA"),
                "Ready-made material: his story, photo, link and a short script, plus a new real person every week if you'd like more.",
                "A strong follow-up if a donor steps forward: we'd bring that news to you first.",
                "A year-end impact report showing what your audience made possible."],
         ask=("Would KOAA share William's story with your viewers, in Positively Colorado, on air or on social? "
              "Here is a short version you can use as is:")),
    dict(key="04-wkbw", org="WKBW 7 News (Buffalo)", short="WKBW",
         to="news@wkbw.com", source="https://support.wkbw.com/support/solutions/articles/5000845066-have-a-news-tip-or-story-suggestion-",
         greeting="Dear 7 News team,",
         subject="A Buffalo Strong kind of story: a 3-year-old who needs a living kidney donor",
         why=("Your Buffalo Strong stories show Western New Yorkers showing up for each other. This week's Save One Alert is "
              "about the biggest way one person can show up for another: 3-year-old William Fritts needs a living kidney donor."),
         gains=["A human story with something viewers can do today, and no money ask.",
                COMMON_GAIN_NAME.format(n="WKBW"),
                "Ready-made material: his story, photo, link and a short script, plus a new real person every week if you want a recurring feature.",
                "A New York connection: Save One Person started in New York, and Good Day New York on FOX 5 has aired one of our alerts.",
                "A year-end impact report showing what your audience made possible."],
         ask=("Would 7 News share William's story with your viewers, on air or on your social pages? "
              "Here is a short version you can use as is:")),
    dict(key="05-wrtv", org="WRTV 6 (Indianapolis)", short="WRTV",
         to="news@wrtv.com", source="https://support.wrtv.com/support/solutions/articles/5000845052-have-a-news-tip-or-story-suggestion-",
         greeting="Dear WRTV news team,",
         subject="A good-news story waiting to happen for Good Morning Indiana: a 3-year-old needs a living kidney donor",
         why=("Good Morning Indiana ends every year by looking back at its best good-news stories. This week's Save One Alert "
              "could be the start of one for 2027: 3-year-old William Fritts needs a living kidney donor, and the right "
              "Hoosier could be watching."),
         gains=["A hopeful story with a clear call to action, and no money ask.",
                COMMON_GAIN_NAME.format(n="WRTV"),
                "Ready-made material: his story, photo, link and a short script, plus a new real person every week if you'd like more.",
                "A strong follow-up if a donor steps forward: we'd bring that news to you first.",
                "A year-end impact report showing what your audience made possible."],
         ask=("Would WRTV share William's story with your viewers, on air or on social? "
              "Here is a short version you can use as is:")),
    dict(key="06-aft", org="American Federation of Teachers (AFT)", short="AFT",
         to="aftpress@aft.org", source="https://www.aft.org/press?page=8",
         greeting="Dear AFT Media Affairs team,",
         subject="For AFT members: a 3-year-old who needs a living kidney donor, and an easy way to help",
         why=("The AFT's 1.875 million members, teachers, nurses and health professionals, spend their lives caring for other "
              "people's children and patients. This week's Save One Alert gives them one more way to do that: 3-year-old "
              "William Fritts needs a living kidney donor."),
         gains=["A meaningful item for your member newsletters or social channels: a real child and a clear way to help, with no money ask.",
                COMMON_GAIN_NAME.format(n="The AFT"),
                "Ready-made content: a short blurb, photo and link, so it takes minutes to share.",
                "A story your health-care members will understand better than anyone, and may want to pass on to their own networks.",
                "A year-end impact report you can share with your leadership and members."],
         ask=("Would the AFT share William's story with your members, in a newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="07-ibew", org="IBEW (International Brotherhood of Electrical Workers)", short="IBEW",
         to="media@ibew.org", source="https://ibew.org/Media",
         greeting="Dear IBEW Media Department,",
         subject="For The Electrical Worker: a 3-year-old who needs a living kidney donor",
         why=("The Electrical Worker has reached IBEW members and retirees since 1893, and your brothers and sisters are known "
              "for showing up for each other. This week's Save One Alert is a chance to show up for a little boy: 3-year-old "
              "William Fritts needs a living kidney donor."),
         gains=["A short, meaningful item for The Electrical Worker or your social channels: a real child and a clear way to help, with no money ask.",
                COMMON_GAIN_NAME.format(n="The IBEW"),
                "Ready-made content: a blurb, photo and link, so it takes minutes to run.",
                "Member pride: the chance to say an IBEW member or retiree helped a child find his donor.",
                "A year-end impact report you can share with your leadership and members."],
         ask=("Would the IBEW share William's story with your members, in The Electrical Worker, the email edition or on social? "
              "Here is a short version you can use as is:")),
    dict(key="08-thrivent", org="Thrivent", short="Thrivent",
         to="mediarelations@thrivent.com", source="https://newsroom.thrivent.com/",
         greeting="Dear Thrivent media relations team,",
         subject="For Thrivent members: a way to put faith into action for a 3-year-old who needs a kidney",
         why=("Thrivent members have completed more than a million Thrivent Action Team projects, which says a lot about how "
              "they put faith into action. This week's Save One Alert offers one of the most personal ways to do that: "
              "3-year-old William Fritts needs a living kidney donor."),
         gains=["A meaningful item for your member communications or social channels: a real child and a clear way to help, with no money ask.",
                COMMON_GAIN_NAME.format(n="Thrivent"),
                "Ready-made content: a short blurb, photo and link each week, written for you.",
                "A natural idea for Action Teams: members could host a living-donor awareness gathering in their community.",
                "A year-end impact report you can share with your members."],
         ask=("Would Thrivent share William's story with your members, in a newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="09-modern-woodmen", org="Modern Woodmen of America", short="Modern Woodmen",
         to="Communications@modern-woodmen.org", source="https://www.modern-woodmen.org/about-us/news-and-media/",
         greeting="Dear Modern Woodmen communications team,",
         subject="For Modern Woodmen members: a 3-year-old who needs a living kidney donor",
         why=("Modern Woodmen's chapters and Do-Good Grants help members turn good intentions into local action. This week's "
              "Save One Alert is about someone your members can help without spending a dollar: 3-year-old William Fritts, "
              "who needs a living kidney donor."),
         gains=["A meaningful item for your member magazine, chapter news or social channels, with no money ask.",
                COMMON_GAIN_NAME.format(n="Modern Woodmen"),
                "Ready-made content: a short blurb, photo and link, so it takes minutes to share.",
                "A ready idea for a Do-Good event: a living-donor awareness evening, with our materials.",
                "A year-end impact report you can share with your members."],
         ask=("Would Modern Woodmen share William's story with your members, in a newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="10-ucc", org="United Church of Christ (UCC News)", short="the UCC",
         to="newsteam@ucc.org", source="https://www.ucc.org/press-center/",
         greeting="Dear UCC News team,",
         subject="For UCC congregations: a 3-year-old who needs a living kidney donor",
         why=("UCC News reaches congregations in all 33 conferences, and your weekly and monthly newsletters are where people "
              "look for ways to love their neighbors. This week's Save One Alert offers a very direct one: 3-year-old "
              "William Fritts needs a living kidney donor."),
         gains=["A meaningful item for UCC News, your newsletters or social channels: a real child and a clear way to help, with no money ask.",
                COMMON_GAIN_NAME.format(n="The UCC"),
                "Ready-made content: a short blurb, photo and link that pastors can share from the pulpit or in a bulletin.",
                "A story of neighbor-love your congregations can act on right away.",
                "A year-end impact report you can share with your conferences."],
         ask=("Would the UCC share William's story with your congregations, in a newsletter or on social? "
              "Here is a short version you can use as is:")),
]

P = 'style="margin:0 0 14px 0"'
A = 'style="color:#0a7d5a"'

FOOTER_HTML = f"""<table cellpadding="0" cellspacing="0" border="0" style="margin-top:20px;border-top:2px solid #0f2a4a;padding-top:12px;font-family:Arial,Helvetica,sans-serif;max-width:560px">
<tr><td style="font-size:14px;color:#0f2a4a;line-height:1.5"><b>Lauren Finkelstein</b>, Founder<br>Save One Person &middot; <a href="{SITE}" {A}>saveonepersonnow.org</a><br>917-572-6385 &middot; <a href="mailto:Save1Person@aol.com" {A}>Save1Person@aol.com</a></td></tr>
<tr><td style="padding-top:12px;font-size:13px;color:#555;line-height:1.7"><b style="color:#0f2a4a;letter-spacing:1px">IN THE MEDIA</b><br>
<a href="https://www.saveonepersonnow.org/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon" {A}>&#9654; FOX 5 Good Day New York: our Save One Alert for mom Elaine DeLeon</a><br>
<a href="https://www.saveonepersonnow.org/media/tony-robbins-podcast-features-founder-of-save-one-person-the-gift-of-g" {A}>&#9654; The Tony Robbins Podcast: &quot;The Gift of Gratitude&quot;</a><br>
<a href="https://www.saveonepersonnow.org/media/nycs-top-50-heroes-1010-wins-features-lauren-finkelstein" {A}>&#9654; 1010 WINS: NYC&rsquo;s Top 50 Heroes, Lauren Finkelstein</a><br>
Also seen on PIX11 and NY1 News.</td></tr></table>"""

FOOTER_TEXT = """Lauren Finkelstein, Founder
Save One Person · https://www.saveonepersonnow.org
917-572-6385 · Save1Person@aol.com

IN THE MEDIA
FOX 5 Good Day New York: our Save One Alert for mom Elaine DeLeon
https://www.saveonepersonnow.org/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon
The Tony Robbins Podcast: "The Gift of Gratitude"
https://www.saveonepersonnow.org/media/tony-robbins-podcast-features-founder-of-save-one-person-the-gift-of-g
1010 WINS: NYC's Top 50 Heroes, Lauren Finkelstein
https://www.saveonepersonnow.org/media/nycs-top-50-heroes-1010-wins-features-lauren-finkelstein
Also seen on PIX11 and NY1 News."""

e = html.escape
manifest = []
for L in LETTERS:
    gname = L['short'][4:] if L['short'].startswith('the ') else L['short']
    gains_html = "".join(f'<li style="margin-bottom:6px">{e(g)}</li>' for g in L["gains"])
    body_html = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">
<p style="margin:0 0 16px 0"><img src="cid:att0" width="220" alt="Save One Person"></p>
<p {P}>{e(L['greeting'])}</p>
<p {P}>{e(L['why'])}</p>
<p {P}>{e(INTRO)}</p>
<p {P}>{e(ALERT)}</p>
<p style="margin:18px 0 6px 0;font-weight:bold;color:#0f2a4a">What {e(L['short'] if not L['short'].startswith('the ') else L['short'][4:])} gains</p>
<ul style="margin:0 0 14px 18px;padding:0">{gains_html}</ul>
<p {P}>{e(L['ask'])}</p>
<div style="border-left:4px solid #0a7d5a;padding:12px 14px;margin:0 0 14px 0"><b>Ready to copy and share:</b><br>{e(BLURB)} <a href="{STORY}" {A}>Read William&#39;s story</a></div>
<p {P}>To see what a full Save One Alert looks like, here is <a href="{PREVIEW}" {A}>a recent issue</a>, ready to forward. Anyone can get it every week by signing up at <a href="{SITE}" {A}>saveonepersonnow.org</a>.</p>
<p {P}>If it's easier to talk it through, I'd be glad to set up a 15-minute call at a time that works for you.</p>
<p {P}>And if this isn't a fit, just reply &quot;no thanks&quot; and you won&#39;t hear from us again.</p>
<p style="margin:0">Warmly,<br>Lauren</p>
{FOOTER_HTML}</div>"""
    gains_txt = "\n".join(f"- {g}" for g in L["gains"])
    gname = L['short'][4:] if L['short'].startswith('the ') else L['short']
    body_txt = f"""{L['greeting']}

{L['why']}

{INTRO}

{ALERT}

What {gname} gains
{gains_txt}

{L['ask']}

READY TO COPY AND SHARE:
{BLURB}
Read William's story: {STORY}

To see what a full Save One Alert looks like, here is a recent issue, ready to forward: {PREVIEW}
Anyone can get it every week by signing up at {SITE}

If it's easier to talk it through, I'd be glad to set up a 15-minute call at a time that works for you.

And if this isn't a fit, just reply "no thanks" and you won't hear from us again.

Warmly,
Lauren

{FOOTER_TEXT}
"""
    hp = os.path.join(OUT, L["key"] + ".html"); tp = os.path.join(OUT, L["key"] + ".txt")
    open(hp, "w").write(body_html); open(tp, "w").write(body_txt)
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    manifest.append(dict(key=L["key"], org=L["org"], to=L["to"], subject=L["subject"], source=L["source"],
                         html=f"sha256:{sha(hp)}:{hp}", text=f"sha256:{sha(tp)}:{tp}"))
logo = os.path.join(OUT, "logo-600.png")
json.dump(dict(logo=f"sha256:{hashlib.sha256(open(logo,'rb').read()).hexdigest()}:{logo}", letters=manifest),
          open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
print(json.dumps(manifest[0], indent=1))
