"""Build the Thursday Dec 24, 2026 'Save One Person unit' invitations (MEDIA STATIONS ONLY).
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
    "Recognition from us: we'd name {s} as a Save One Person partner station on our website and social media (Instagram, Facebook, TikTok) and in our weekly Save One Alert email.",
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
 dict(key="01-wowt", org="First Alert 6 / WOWT (Omaha)", short="First Alert 6", to="news@firstalert6.com",
      source="https://www.wowt.com/about-us/contact-us", area="the Omaha area",
      greeting="Dear Mikel Lauber and the First Alert 6 news team,",
      subject="An idea for First Alert 6: a Save One Person unit for Omaha",
      why=("First Alert 6 asks viewers to send in community requests through its Community First program, and that "
           "kind of neighbor-helping-neighbor coverage is exactly where this idea fits. Some of the most powerful "
           "stories a station can tell are about someone nearby who needs a living organ donor, because the person "
           "who can save them is often watching."),
      gains=["A recurring, positive local story with a clear call to action: viewers can actually help a neighbor.",
             "Stories that bring the Omaha community together and show First Alert 6 at its most local."]),
 dict(key="02-kwqc", org="KWQC TV6 (Quad Cities)", short="KWQC TV6", to="news@kwqc.com",
      source="https://www.kwqc.com/about-us/contact-us", area="the Quad Cities, on both sides of the river",
      greeting="Dear Mareah Ruefer and the KWQC TV6 news team,",
      subject="An idea for KWQC TV6: a Save One Person unit for the Quad Cities",
      why=("TV6 serves viewers in both Iowa and Illinois, and your team already digs into stories that make a real "
           "difference for families through TV6 Investigates. A Save One Person unit would add a different kind of "
           "story: someone in the Quad Cities who needs a living organ donor, told so the right viewer steps forward."),
      gains=["A recurring local story that viewers in both states can act on, not just watch.",
             "Coverage that shows TV6 as the station that helps Quad Cities families in a crisis."]),
 dict(key="03-kttc", org="KTTC (Rochester, MN)", short="KTTC", to="news@kttc.com",
      source="https://www.kttc.com/about-us/contact-us", area="southeast Minnesota",
      greeting="Dear Zach Fuller and the KTTC news team,",
      subject="An idea for KTTC: a Save One Person unit for southeast Minnesota",
      why=("Rochester is home to Mayo Clinic, and people come to your city from all over the world hoping for a "
           "transplant or a medical miracle. That makes KTTC a natural home for stories about people who need a "
           "living organ donor, both your neighbors and the families who come to Rochester for care."),
      gains=["A recurring story that fits Rochester's identity as a medical city, with a clear way for viewers to help.",
             "Hopeful, human coverage that stands out in the news lineup."]),
 dict(key="04-dakota-news-now", org="Dakota News Now (Sioux Falls)", short="Dakota News Now",
      to="news@dakotanewsnow.com", source="https://www.dakotanewsnow.com/about-us/contact-us/",
      area="Sioux Falls and the region you cover",
      greeting="Dear Dakota News Now team,",
      subject="An idea for Dakota News Now: a Save One Person unit for the Sioux Falls area",
      why=("Dakota News Now reaches families across a big, close-knit region where people show up for each other. "
           "That's exactly what a living organ donor story needs: the right neighbor seeing it at the right time."),
      gains=["A recurring local story with a clear call to action that viewers can act on.",
             "Coverage that shows Dakota News Now helping families in your region when it matters most."]),
 dict(key="05-kmvt", org="KMVT (Twin Falls, ID)", short="KMVT", to="newstips@kmvt.com",
      source="https://www.kmvt.com/about-us/contact-us", area="the Magic Valley",
      greeting="Dear Adam Stocksdale and the KMVT news team,",
      subject="An idea for KMVT: a Save One Person unit for the Magic Valley",
      why=("KMVT is the Magic Valley's own station, from Rise and Shine in the morning to the evening news. In a "
           "community where people know their neighbors, a story about someone who needs a living organ donor can "
           "reach the one person who can say yes."),
      gains=["A recurring local story for the Magic Valley that viewers can act on, a natural fit for Rise and Shine.",
             "Coverage that shows KMVT helping local families when it matters most."]),
 dict(key="06-boise-state-public-radio", org="Boise State Public Radio", short="Boise State Public Radio",
      to="kbsxnewsroom@boisestate.edu", source="https://www.boisestatepublicradio.org/contact", area="Idaho",
      greeting="Dear Boise State Public Radio newsroom,",
      subject="An idea for Boise State Public Radio: a Save One Person unit for Idaho",
      why=("Through Idaho Matters and your newsroom, Boise State Public Radio gives Idahoans room for the long, human "
           "conversations. A Save One Person unit would bring listeners the story of someone in Idaho who needs a "
           "living organ donor, told so that the right listener steps forward."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "Natural segments for Idaho Matters: the patient, the family and, we hope, the donor who says yes."]),
 dict(key="07-kgou", org="KGOU (Oklahoma)", short="KGOU", to="news@kgou.org",
      source="https://www.kgou.org/contact-us", area="central Oklahoma",
      greeting="Dear Logan Layden and the KGOU newsroom,",
      subject="An idea for KGOU: a Save One Person unit for Oklahoma",
      why=("KGOU listens to its audience, from How Curious answering listeners' own questions to your statewide "
           "reporting. A Save One Person unit would bring listeners the story of an Oklahoman who needs a living "
           "organ donor, and a simple way to help."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "Stories that connect listeners across Oklahoma around one neighbor who needs help."]),
 dict(key="08-red-river-radio", org="Red River Radio (Shreveport)", short="Red River Radio",
      to="rrrnewsroom@lsus.edu", source="https://www.redriverradio.org/contact-us",
      area="the ArkLaTex",
      greeting="Dear Jeff Ferrell and the Red River Radio newsroom,",
      subject="An idea for Red River Radio: a Save One Person unit for the ArkLaTex",
      why=("Red River Radio serves listeners across Louisiana, Arkansas and Texas from LSU Shreveport. A Save One "
           "Person unit would bring them the story of someone in the ArkLaTex who needs a living organ donor, told "
           "so the right listener steps forward."),
      gains=["A recurring, public-service story that listeners can act on, in the spirit of public radio.",
             "Stories that connect listeners in three states around one neighbor who needs help."]),
 dict(key="09-walb", org="WALB News 10 (Albany, GA)", short="WALB", to="news@walb.com",
      source="https://www.walb.com/about-us/contact-us/", area="South Georgia",
      greeting="Dear Jerry Goodman and the WALB newsroom,",
      subject="An idea for WALB: a Save One Person unit for South Georgia",
      why=("WALB covers communities all across South Georgia, many of them small towns where neighbors rally around "
           "each other. That's exactly what a living organ donor story needs: the right neighbor seeing it at the "
           "right time."),
      gains=["A recurring local story with a clear call to action that viewers can act on.",
             "Coverage that shows WALB helping South Georgia families when it matters most."]),
 dict(key="10-wrdw", org="WRDW News 12 (Augusta, GA)", short="News 12", to="newsroom@wrdw.com",
      source="https://www.wrdw.com/about-us/contact-us", area="the Augusta area, on both sides of the river",
      greeting="Dear Estelle Parsley and the News 12 team,",
      subject="An idea for News 12: a Save One Person unit for the Augusta area",
      why=("News 12 serves families in both Georgia and South Carolina, and alongside the news you produce your own "
           "lifestyle programming. A Save One Person unit would fit both: the story of a local person who needs a "
           "living organ donor, told so the right viewer steps forward."),
      gains=["A recurring local story that viewers in both states can act on, not just watch.",
             "Hopeful, human coverage that works in the news or in your lifestyle shows."]),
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
<p style="margin:0">Warm regards, and happy holidays,<br>Lauren</p>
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

Warm regards, and happy holidays,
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
print(len(manifest), "letters")
