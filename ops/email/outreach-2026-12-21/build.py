"""Build the 10 Monday Dec 21, 2026 "Share the Save One Alert" letters (HTML + plain text)."""
import html, json, os, hashlib

OUT = os.path.dirname(os.path.abspath(__file__))
STORY = "https://www.saveonepersonnow.org/urgent-requests/riyanshi-das"
NKR = "https://www.nkr.org/KKP525"
SITE = "https://www.saveonepersonnow.org"
PREVIEW = "https://www.saveonepersonnow.org/newsletter-preview.html"

INTRO = ("Save One Person is a 501(c)(3) nonprofit that uses the media to help people find a living organ donor "
         "or a medical miracle. We started in New York, and our work has been covered by PIX11, NY1, FOX 5 and "
         "1010 WINS, and I was a guest on the Tony Robbins Podcast.")
ALERT = ("Every week we publish the Save One Alert: one real person who needs a living organ donor, and exactly how "
         "anyone can help. Living donors save lives today, and often the right person steps forward simply because "
         "someone saw the story.")
BLURB = ("Riyanshi Das is 12 years old, lives in Georgia, and needs a living kidney donor. A rare disease called FSGS "
         "has scarred her kidneys, and now both are failing. You don't have to be her match to help: anyone can start "
         "screening for Riyanshi with the National Kidney Registry at nkr.org/KKP525 (starting does not commit "
         "you to donating), and if you're not her match you can still donate on her behalf through a paired exchange. "
         "Can't donate? Share her story. The right person may be one share away.")

LETTERS = [
    dict(key="01-fox5-atlanta", org="FOX 5 Atlanta (Good Day Atlanta)", short="Good Day Atlanta",
         to="gooddayatlanta@fox.com", source="https://fox5atlanta.com/about-us",
         greeting="Dear Good Day Atlanta team,",
         subject="A Georgia 7th grader needs a living kidney donor: a ready-to-air story for Good Day Atlanta",
         why=("Good Day Atlanta is how much of Georgia starts its morning, and this week's Save One Alert is about "
              "a Georgia girl: 12-year-old Riyanshi Das, who needs a living kidney donor. Your sister station's "
              "Good Day New York has already aired one of our Save One Alerts, for a mom named Elaine DeLeon, so "
              "you can see how the format works on air."),
         gains=["A strong local story with a clear call to action: viewers can do something today (get screened or share), with no money ask.",
                "Your station's name on a life-saving story people share: we thank media partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made material: her story, photo, the screening link and a short script, plus a new real person every week if you want a recurring feature.",
                "Goodwill with Georgia families: the chance to say Good Day Atlanta helped a local child find her donor.",
                "A year-end impact report showing what your audience made possible."],
         ask=("Would Good Day Atlanta share Riyanshi's story with your viewers, on air or on your social pages? "
              "And if it works well, we'd love to send you each week's Save One Alert. Here is a short version you can use as is:")),
    dict(key="02-ajc", org="The Atlanta Journal-Constitution", short="the AJC",
         to="communitynews@ajc.com", source="https://ajc.com/online/frequently-asked-questions-about-the-ajc-newsroom/PqkW7i5cIj1j0hxKELXaWO",
         greeting="Dear AJC community news team,",
         subject="Community news: 12-year-old Riyanshi Das of Georgia needs a living kidney donor",
         why=("The AJC is where Georgians look for what's happening in their own communities, and this week's Save One "
              "Alert is about one of your readers' neighbors: 12-year-old Riyanshi Das of Georgia, who needs a living "
              "kidney donor."),
         gains=["A local human story with something readers can act on right away, and no money ask.",
                "The AJC's name on a life-saving story people share: we credit and thank media partners on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: her story, photo and the screening link, verified with her family's National Kidney Registry page.",
                "A strong follow-up if a donor steps forward: we'd bring that news to you first.",
                "A year-end impact report on what your readers made possible."],
         ask=("Would the AJC share Riyanshi's story with your readers, in community news, a newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="03-rough-draft-atlanta", org="Rough Draft Atlanta", short="Rough Draft",
         to="editor@roughdraftatlanta.com", source="https://roughdraftatlanta.com/contact/",
         greeting="Dear Rough Draft Atlanta editors,",
         subject="For your Atlanta newsletters: a Georgia girl who needs a living kidney donor",
         why=("Rough Draft's free Atlanta newsletters reach people who care about their neighborhoods, and this week's "
              "Save One Alert is about a Georgia neighbor: 12-year-old Riyanshi Das, who needs a living kidney donor."),
         gains=["A short, meaningful item for your newsletters: a real local person and a clear way to help, with no money ask.",
                "Rough Draft's name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: a blurb, photo and link, so it takes minutes to run.",
                "Reader loyalty: independent local news that helps a neighbor find a donor is news people remember.",
                "A year-end impact report on what your readers made possible."],
         ask=("Would Rough Draft share Riyanshi's story in one of your newsletters or on social? "
              "Here is a short version you can use as is:")),
    dict(key="04-india-currents", org="India Currents", short="India Currents",
         to="editor@indiacurrents.com", source="https://indiacurrents.com/contact/",
         greeting="Dear India Currents editors,",
         subject="For India Currents readers: 12-year-old Riyanshi Das needs a living kidney donor",
         why=("India Currents has spoken for and with the Indian American community for decades, and this week's Save "
              "One Alert is about a girl your readers will want to know: 12-year-old Riyanshi Das. She was first diagnosed "
              "with kidney disease in India in 2022, now lives in Georgia, and needs a living kidney donor."),
         gains=["A community story with a clear, positive action for readers anywhere in the U.S., and no money ask.",
                "India Currents' name on a life-saving story people share: we thank media partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: her story, photo and screening link, taken from her family's National Kidney Registry page.",
                "A powerful follow-up story if a donor comes forward through your readers.",
                "A year-end impact report on what your readers made possible."],
         ask=("Would India Currents share Riyanshi's story with your readers, online, in your newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="05-khabar", org="Khabar magazine (Atlanta)", short="Khabar",
         to="letters@khabar.com", source="https://khabar.com/contact/",
         greeting="Dear Khabar editors,",
         subject="For Khabar readers in Georgia: Riyanshi Das, 12, needs a living kidney donor",
         why=("Khabar is the magazine Georgia's Indian American families read about their own community, and this week's "
              "Save One Alert is about a Georgia girl your readers will want to help: 12-year-old Riyanshi Das, who was "
              "first diagnosed with kidney disease in India in 2022 and now needs a living kidney donor."),
         gains=["A local story with a clear way for readers to help, and no money ask.",
                "Khabar's name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: her story, photo and screening link, ready for print, web or social.",
                "Community pride: the chance to say Khabar readers helped one of Georgia's own children find a donor.",
                "A year-end impact report on what your readers made possible."],
         ask=("Would Khabar share Riyanshi's story with your readers, in the magazine, online or on social? "
              "Here is a short version you can use as is:")),
    dict(key="06-tv-asia", org="TV Asia", short="TV Asia",
         to="info@tvasiausa.com", source="https://tvasiausa.com/?p=3786",
         greeting="Dear TV Asia team,",
         subject="A story for TV Asia viewers: 12-year-old Riyanshi Das needs a living kidney donor",
         why=("TV Asia has connected South Asian families across North America since 1993, and this week's Save One "
              "Alert is about a girl your viewers can help: 12-year-old Riyanshi Das, who was first diagnosed with kidney "
              "disease in India in 2022, now lives in Georgia, and needs a living kidney donor."),
         gains=["A community segment with a clear call to action for viewers anywhere in the U.S., and no money ask.",
                "TV Asia's name on a life-saving story people share: we thank media partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made material: her story, photo, the screening link and a short script, plus a new real person each week if you'd like a recurring feature.",
                "Goodwill with your community: the chance to say TV Asia viewers helped a child find her donor.",
                "A year-end impact report on what your viewers made possible."],
         ask=("Would TV Asia share Riyanshi's story with your viewers, on air, online or on social? "
              "Here is a short version you can use as is:")),
    dict(key="07-indiaspora", org="Indiaspora", short="Indiaspora",
         to="communityrelations@indiaspora.org", source="https://indiaspora.org/contact/",
         greeting="Dear Indiaspora community relations team,",
         subject="For the Indiaspora network: a 12-year-old in Georgia needs a living kidney donor",
         why=("Indiaspora brings together Indian American leaders who want to make a difference, and this week's Save One "
              "Alert offers a very direct way to do that: 12-year-old Riyanshi Das, first diagnosed with kidney disease in "
              "India in 2022 and now living in Georgia, needs a living kidney donor."),
         gains=["A meaningful, ready-to-share item for your members and followers: a real person and a clear way to help, with no money ask.",
                "Indiaspora's name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: a short blurb, photo and link, so it takes minutes to share.",
                "Proof of your network's reach: if a donor comes forward, that is a story worth telling together.",
                "A year-end impact report you can share with your board and members."],
         ask=("Would Indiaspora share Riyanshi's story with your network, in a newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="08-sewa", org="Sewa International USA", short="Sewa International",
         to="info@sewausa.org", source="https://sewausa.org/FAQs",
         greeting="Dear Sewa International team,",
         subject="For Sewa volunteers: a way to help a 12-year-old find a living kidney donor",
         why=("With 43 chapters across 25 states, Sewa's volunteers show up for people in need, and this week's Save One "
              "Alert is about someone they can help without leaving home: 12-year-old Riyanshi Das of Georgia, who needs a "
              "living kidney donor."),
         gains=["A ready-to-run item for your chapters and volunteers: a real person, a clear way to help, and no money ask.",
                "Sewa's name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: a blurb, photo and link each week, written for you.",
                "Volunteer pride: the chance to say Sewa volunteers helped a child find her donor.",
                "A year-end impact report you can share with your chapters and supporters."],
         ask=("Would Sewa share Riyanshi's story with your chapters and volunteers, in a newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="09-aahoa", org="AAHOA (Asian American Hotel Owners Association)", short="AAHOA",
         to="pr@aahoa.com", source="https://aahoa.com/about-aahoa/contact",
         greeting="Dear AAHOA communications team,",
         subject="From Atlanta to your members: a Georgia girl who needs a living kidney donor",
         why=("AAHOA is headquartered in Atlanta and its members are woven into communities across the country, and this "
              "week's Save One Alert is about a Georgia girl: 12-year-old Riyanshi Das, who needs a living kidney donor."),
         gains=["A meaningful item for your member newsletter or social channels: a real person and a clear way to help, with no money ask.",
                "AAHOA's name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: a short blurb, photo and link, so it takes minutes to share.",
                "Hometown goodwill: an Atlanta-based association helping a Georgia family's search, which fits the spirit of the AAHOA Charitable Foundation.",
                "A year-end impact report you can share with your leadership and members."],
         ask=("Would AAHOA share Riyanshi's story with your members, in your newsletter or on social? "
              "Here is a short version you can use as is:")),
    dict(key="10-georgia-pta", org="Georgia PTA", short="Georgia PTA",
         to="office@georgiapta.org", source="https://georgiapta.org/about/contact-us",
         greeting="Dear Georgia PTA team,",
         subject="For Georgia PTA families: a 7th grader in Georgia needs a living kidney donor",
         why=("Georgia PTA speaks for families and children across the state, and this week's Save One Alert is about a "
              "Georgia child: 12-year-old Riyanshi Das, a 7th grader who needs a living kidney donor. Her own words: "
              "\"I want to go back to my normal life where I can roam around with my friends.\""),
         gains=["A meaningful item for your parent newsletter or social pages: a real Georgia child and a clear way for adults to help, with no money ask.",
                "Georgia PTA's name on a life-saving story people share: we thank partners by name on our social channels and in our outreach to about 16,000 media contacts.",
                "Ready-made content: a short blurb, photo and link, so it takes minutes to share.",
                "Pride for your members: the chance to say Georgia parents helped a Georgia child find her donor.",
                "A year-end impact report on what your members made possible."],
         ask=("Would Georgia PTA share Riyanshi's story with your members, in a newsletter or on social? "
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
<div style="border-left:4px solid #0a7d5a;padding:12px 14px;margin:0 0 14px 0"><b>Ready to copy and share:</b><br>{e(BLURB)} <a href="{STORY}" {A}>Read Riyanshi&#39;s story</a> &middot; <a href="{NKR}" {A}>Get screened: nkr.org/KKP525</a></div>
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
Read Riyanshi's story: {STORY}
Get screened: {NKR}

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
