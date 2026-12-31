"""Build the Thursday Dec 31, 2026 'Save One Person unit' invitations (MEDIA STATIONS ONLY).
No fees, no money ask. William's donor page linked as an example of the kind of story a unit would tell."""
import html, json, os, hashlib
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.saveonepersonnow.org"
WILLIAM = "https://www.saveonepersonnow.org/urgent-requests/help-william-find-a-living-kidney-donor"
FOX = "https://www.saveonepersonnow.org/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon"

INTRO = ("I'm Lauren Finkelstein, founder of Save One Person, a 501(c)(3) nonprofit that uses the media to help people "
         "find a living organ donor or a medical miracle. We started in New York (I'm now based in Miami), and our "
         "Save One Alerts have aired on PIX11, NY1, FOX 5 and 1010 WINS.")
IDEA = ("I'd like to invite {s} to start its own Save One Person unit: a regular segment or feature where {s} tells "
        "the story of someone in {area} who needs a life-saving organ from a living donor, or a medical miracle, so "
        "the right person can see it and step forward. You would use the Save One Person name and approach, and we "
        "would support you with the way we tell these stories, our Save One Alert format, and help with families who "
        "reach out to us. It's a partner segment, not a franchise, and there are no fees.")
EXAMPLE = ("Here is the kind of story a unit tells: William Fritts is 3 years old and needs a living kidney donor; SNL "
           "and Nickelodeon star Madisyn Shipman is supporting his search.")
GAINS_COMMON = [
    "Ready-made story support: our Save One Alert format, our experience and help with families, so your team isn't starting from scratch.",
    "Recognition from us: we'd name {s} as a Save One Person media partner on our website and social media (Instagram, Facebook, TikTok) and in our weekly Save One Alert email.",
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

LETTERS = [
 dict(key="01-live5-wcsc", org="Live 5 News WCSC (Charleston, SC)", short="Live 5", to="wcscdesk@live5news.com",
      source="https://www.live5news.com/about-us", area="the Lowcountry",
      greeting="Dear Jennifer Martin and the Live 5 News team,",
      subject="An idea for Live 5: a Save One Person unit for the Lowcountry",
      why=("Live 5 already gives the Lowcountry a lot of room for community stories, from We the People and In Your "
           "Community to Good News. A Save One Person unit would add a powerful new kind of local story: someone "
           "nearby who needs a living organ donor, told so the right viewer can step forward."),
      gains=["A recurring local story with a clear call to action: viewers can actually help a neighbor.",
             "A natural fit next to your community and Good News coverage, showing Live 5 at its most local."]),
 dict(key="02-wbko", org="WBKO 13 (Bowling Green, KY)", short="WBKO", to="news@wbko.com",
      source="https://www.wbko.com/about-us/contact-us", area="South Central Kentucky",
      greeting="Dear WBKO news team,",
      subject="An idea for WBKO: a Save One Person unit for South Central Kentucky",
      why=("WBKO celebrates the people of South Central Kentucky through features like Hometown Hero and Good News. "
           "A Save One Person unit fits right alongside them: the story of a neighbor who needs a living organ donor, "
           "and maybe, one day, the story of the local hero who says yes."),
      gains=["A recurring local story that viewers can act on, not just watch.",
             "Stories that pair naturally with Hometown Hero: the patient, and the donor who steps forward."]),
 dict(key="03-abc10", org="ABC10 KXTV (Sacramento)", short="ABC10", to="desk@abc10.com",
      source="https://news10.net/contact-us", area="Sacramento, Stockton, Modesto and the communities you cover",
      greeting="Dear ABC10 team,",
      subject="An idea for ABC10: a Save One Person unit for Northern California",
      why=("ABC10 reaches a big, diverse audience across Sacramento, Stockton and Modesto. Somewhere in that audience "
           "is often the one person who could save a neighbor's life by becoming a living organ donor, if they only "
           "knew the story."),
      gains=["A recurring local story with a clear call to action that viewers across your region can act on.",
             "Hopeful, human coverage that shows ABC10 helping families when it matters most."]),
 dict(key="04-wuot", org="WUOT 91.9 FM (Knoxville, NPR)", short="WUOT", to="news@wuot.org",
      source="https://www.wuot.org/about-WUOT", area="East Tennessee",
      greeting="Dear WUOT newsroom,",
      subject="An idea for WUOT: a Save One Person unit for East Tennessee",
      why=("WUOT's local health coverage and its part in the Appalachia + Mid-South Newsroom show how much your "
           "listeners care about their neighbors' wellbeing. A Save One Person unit would bring them the story of "
           "someone in East Tennessee who needs a living organ donor, told so the right listener steps forward."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "Human stories that fit naturally into your health coverage."]),
 dict(key="05-krdo", org="KRDO NewsChannel 13 (Colorado Springs)", short="KRDO", to="krdonews@krdo.com",
      source="https://krdo.com/about-us/", area="Southern Colorado",
      greeting="Dear KRDO newsroom,",
      subject="An idea for KRDO: a Save One Person unit for Southern Colorado",
      why=("KRDO reaches Southern Colorado on television and radio, which makes it a strong home for a story that only "
           "works if the right person hears it: someone in your area who needs a living organ donor."),
      gains=["A recurring local story that works on TV, radio and online, with a clear way for people to help.",
             "Coverage that shows KRDO helping Southern Colorado families when it matters most."]),
 dict(key="06-ky3", org="KY3 (Springfield, MO)", short="KY3", to="blovelle@ky3.com",
      source="https://ky3.com/about-us/contact-us", area="the Ozarks",
      greeting="Dear KY3 news team,",
      subject="An idea for KY3: a Save One Person unit for the Ozarks",
      why=("KY3 already tells health stories that move people to act, from Buddy Check 3 to Live Life Well and your "
           "Children's Miracle Network coverage. A Save One Person unit would add the story of someone in the Ozarks "
           "who needs a living organ donor, told so the right viewer steps forward."),
      gains=["A recurring local story that fits right beside Live Life Well and Buddy Check 3.",
             "Stories that viewers across the Ozarks can act on, not just watch."]),
 dict(key="07-lpm-wfpl", org="Louisville Public Media / 89.3 WFPL News", short="WFPL", to="news@lpm.org",
      source="https://lpm.org/about-lpm", area="Louisville, Southern Indiana and across Kentucky",
      greeting="Dear WFPL News team,",
      subject="An idea for WFPL: a Save One Person unit for Louisville and Kentucky",
      why=("As the NPR station for Louisville and Southern Indiana, and part of the Kentucky Public Radio Network, WFPL "
           "reaches listeners across the region. A Save One Person unit would bring them the story of a neighbor who "
           "needs a living organ donor, told so the right listener steps forward."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "Stories that can travel across the Kentucky Public Radio Network."]),
 dict(key="08-alaska-public-line-one", org="Alaska Public Media (Line One: Your Health Connection)", short="Line One",
      to="lineone@alaskapublic.org", source="https://www.alaskapublic.org/about/contact", area="Alaska",
      greeting="Dear Line One team,",
      subject="An idea for Line One: a Save One Person segment for Alaska",
      why=("Line One: Your Health Connection gives Alaskans a weekly place to talk openly about their health. A Save "
           "One Person unit would add a recurring segment about someone in Alaska who needs a living organ donor, "
           "plus the questions listeners ask about living donation, so the right person can step forward."),
      gains=["A recurring health segment with a clear call to action that listeners can act on.",
             "Natural call-in conversations: what living donation involves, and how one listener can save a life."]),
 dict(key="09-kmuw", org="KMUW 89.1 (Wichita, NPR)", short="KMUW", to="news@kmuw.org",
      source="https://www.kmuw.org/contact-kmuw", area="Wichita and south-central Kansas",
      greeting="Dear KMUW News team,",
      subject="An idea for KMUW: a Save One Person unit for Wichita",
      why=("From Wichita's Early Edition to the Wichita Journalism Collaborative, KMUW is deeply rooted in its "
           "community. A Save One Person unit would bring listeners the story of a neighbor who needs a living organ "
           "donor, told so the right listener steps forward."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "A natural fit for Wichita's Early Edition and your local reporting."]),
 dict(key="10-wkms", org="WKMS 91.3 (Murray State, KY)", short="WKMS", to="msu.wkmsnews@murraystate.edu",
      source="https://www.wkms.org/contact-wkms", area="western Kentucky and the region you serve",
      greeting="Dear WKMS newsroom,",
      subject="An idea for WKMS: a Save One Person unit for western Kentucky",
      why=("WKMS serves western Kentucky and its neighbors from Murray State, in a region of small towns where people "
           "show up for each other. That's exactly what a living organ donor story needs: the right neighbor hearing "
           "it at the right time."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "Conversations that fit Sounds Good Conversations or your newscasts."]),
]

e = html.escape
manifest = []
for L in LETTERS:
    s = L["short"]
    gains = L["gains"] + [g.format(s=s) for g in GAINS_COMMON]
    idea = IDEA.format(s=s, area=L["area"])
    ask = (f"Could we set up a 15-minute call in January to talk about how a Save One Person unit could work at {s}? "
           "I'm happy to work around your schedule.")
    li = lambda xs: "".join(f'<li style="margin-bottom:6px">{e(x)}</li>' for x in xs)
    body_html = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">
<p style="margin:0 0 16px 0"><img src="cid:att0" width="220" alt="Save One Person"></p>
<p {P}>{e(L['greeting'])}</p>
<p {P}>{e(L['why'])}</p>
<p {P}>{e(INTRO)} Here is FOX 5's story on one of our alerts: <a href="{FOX}" {A}>FOX covers our Save One Alert for mom Elaine DeLeon</a>.</p>
<p {P}>{e(idea)}</p>
<p {P}>{e(EXAMPLE)} His story: <a href="{WILLIAM}" {A}>saveonepersonnow.org/urgent-requests/help-william-find-a-living-kidney-donor</a></p>
<p style="margin:18px 0 6px 0;font-weight:bold;color:#0f2a4a">What {e(s)} gains</p>
<ul style="margin:0 0 14px 18px;padding:0">{li(gains)}</ul>
<p {P}><b>{e(ask)}</b></p>
<p {P}>You can see our work at <a href="{SITE}" {A}>saveonepersonnow.org</a>.</p>
<p {P}>And if this isn&#39;t a fit, just reply &quot;no thanks&quot; and you won&#39;t hear from us again.</p>
<p style="margin:0">Warm regards, and happy New Year,<br>Lauren</p>
{FOOTER_HTML}</div>"""
    t = lambda xs: "\n".join(f"- {x}" for x in xs)
    body_txt = f"""{L['greeting']}

{L['why']}

{INTRO} Here is FOX 5's story on one of our alerts: {FOX}

{idea}

{EXAMPLE} His story: {WILLIAM}

What {s} gains
{t(gains)}

{ask}

You can see our work at {SITE}.

And if this isn't a fit, just reply "no thanks" and you won't hear from us again.

Warm regards, and happy New Year,
Lauren

{FOOTER_TEXT}
"""
    hp = os.path.join(OUT, L["key"] + ".html"); tp = os.path.join(OUT, L["key"] + ".txt")
    open(hp, "w").write(body_html); open(tp, "w").write(body_txt)
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    manifest.append(dict(key=L["key"], org=L["org"], to=L["to"], subject=L["subject"], source=L["source"],
                         html=f"sha256:{sha(hp)}:{hp}", text=f"sha256:{sha(tp)}:{tp}"))
logo = os.path.join(os.path.dirname(OUT), "save-one-person-logo-300.jpg")
json.dump(dict(logo=f"sha256:{hashlib.sha256(open(logo,'rb').read()).hexdigest()}:{logo}", letters=manifest),
          open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
print(len(manifest), "letters")
