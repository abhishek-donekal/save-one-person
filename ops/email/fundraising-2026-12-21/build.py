"""Build the Monday Dec 21, 2026 weekly fundraising pitches (HTML + plain text) for Gmail DRAFTS.
Rules: inline heart logo, "What X gains" before the ask, ask is for Save One Person the organization (never tied
to a patient), "living kidney donor", never "one donor saves 8 lives", press footer FOX 5 / Tony Robbins / 1010 WINS.
"""
import html, json, os, hashlib

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.saveonepersonnow.org"
PARTNERS = "https://www.saveonepersonnow.org/partners"
P = 'style="margin:0 0 14px 0"'
A = 'style="color:#0a7d5a"'

INTRO = ("Save One Person is a 501(c)(3) nonprofit (EIN 84-4214447) that uses the media to help people find a living "
         "organ donor or a medical miracle. Every week we publish a Save One Alert: one real person who needs a living "
         "kidney donor (or a living liver donor), and exactly how anyone can help. We pitch those stories to TV, radio "
         "and print, share them on our social channels and in our weekly Save One Alert email, and help families get "
         "their story told. Our work has been covered by FOX 5, PIX11, NY1 and 1010 WINS, and I was a guest on the "
         "Tony Robbins Podcast.")

STD_GAINS = [
    "Your name next to real, hopeful stories: people finding a living donor because someone saw a Save One Alert.",
    "Earned media: we name our partners in press releases and pitches to our list of about 16,000 media contacts, and thank them on our social channels and in our weekly Save One Alert email.",
    "A year-end impact report you can share with your board, employees and community.",
]

LETTERS = [
    dict(key="01-kidney-transplant-collaborative", org="Kidney Transplant Collaborative", short="the Kidney Transplant Collaborative",
         to="rahram@kidneytransplantcollaborative.com", source="https://kidneytransplantcollaborative.com/grants/",
         ask_amt="$25,000 grant",
         greeting="Dear Dr. Ahram,",
         subject="Grant inquiry: TV and radio alerts that bring forward living kidney donors",
         why=("Your grants page invites organizations working to increase kidney transplants, and that is the only thing "
              "Save One Person does. KTC's support for living kidney donation, including the Living Kidney Donor Support Act, "
              "is exactly the cause our Save One Alerts put in front of the public every week."),
         gains=["A measurable living-donor program: in 2027 we would track every inquiry, screening sign-up and donor lead that comes from each Save One Alert, and report the numbers to KTC.",
                "A media channel for KTC's mission: TV, radio and social stories that show people what living kidney donation really looks like, so more people say yes.",
                "KTC named as the funder of the program in our press releases, alerts and partner page, reaching about 16,000 media contacts.",
                "A year-end impact report with the results, which KTC can use to show what works."],
         ask=("We'd like to ask KTC to consider a $25,000 grant to Save One Person for our 2027 Save One Alerts program: "
              "weekly alerts, media pitching, and the tracking described above. I'd be glad to send a letter of intent in "
              "whatever format you prefer, and to set up a short call with our team.")),
    dict(key="02-madrigal", org="Madrigal Pharmaceuticals", short="Madrigal",
         to="Contributions@Madrigalpharma.com", source="https://www.madrigalpharma.com/?p=190 (portal: https://madrigal.medcompli.com/)",
         ask_amt="$25,000 sponsorship",
         greeting="Dear Madrigal Corporate Giving team,",
         subject="A 2027 liver-health awareness partnership with Save One Person",
         why=("Madrigal's giving supports organizations that help people living with MASH. MASH is now one of the leading "
              "reasons people need a liver transplant, and many of the patients we help are searching for a living liver "
              "donor. We'd love to help more people learn about liver health before it gets that far."),
         gains=["Madrigal as the named sponsor of a 2027 liver-health series: Save One Alerts and short videos about liver disease, early screening and living liver donation.",
                "Your brand next to hopeful, real stories, shared on TV, radio and social media, not a product ad.",
                "Earned media: Madrigal named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "A year-end impact report with reach and response numbers."],
         ask=("We'd like to ask Madrigal to consider a $25,000 sponsorship of Save One Person's 2027 liver-health series. "
              "If you'd prefer that we submit this through your request portal, just let me know which category fits best "
              "(Sponsorship or Community Screening and Educational Events) and we'll file it there.")),
    dict(key="03-ipsen", org="Ipsen US", short="Ipsen",
         to="charitable.contributionsNA@ipsen.com", source="https://www.ipsen.com/us/responsibility/charitable-donations/",
         ask_amt="$25,000 charitable contribution (2027 cycle)",
         greeting="Dear Ipsen Charitable Contributions team,",
         subject="Early 2027 request: helping liver patients find a living donor",
         why=("Ipsen supports health and social services for patients, especially people with rare diseases. Children with "
              "biliary atresia and PFIC, and adults with PBC, can end up needing a liver transplant, and a living liver donor "
              "is often their fastest path. Helping those families find a donor is what Save One Person does. We know your "
              "2026 cycle is closed, so we're writing now to be ready when the 2027 period opens."),
         gains=["Ipsen as a named partner of our 2027 rare liver disease alerts: real families, living liver donation facts and where to get screened.",
                "Your name next to hopeful stories shared on TV, radio and social media, which helps patients and caregivers see Ipsen as a company that shows up for them.",
                "Earned media: Ipsen named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "A year-end impact report with reach and response numbers."],
         ask=("We'd like to ask Ipsen to consider a $25,000 charitable contribution to Save One Person in 2027. When the "
              "2027 window opens we'll send the full package your guidelines ask for (letter, program outline, budget and W-9). "
              "Could you tell us when it opens, or whether we may submit as soon as it does?")),
    dict(key="04-vogler", org="Laura B. Vogler Foundation", short="the Vogler Foundation",
         to="voglerfound@gmail.com", source="https://sites.google.com/site/voglerfoundation/grant-application",
         ask_amt="$5,000 project grant",
         greeting="Dear Trustees of the Laura B. Vogler Foundation,",
         subject="Save One Person: a New York project for your January 1 deadline",
         why=("Your foundation supports the health and well-being of the disadvantaged and the elderly in New York City and "
              "Long Island. Save One Person started in New York, and many of the people we help are New Yorkers who need a "
              "living kidney donor and don't have the network or the money to find one on their own."),
         gains=["A specific, one-time project: New York Save One Alerts in 2027, telling the stories of New York City and Long Island patients who need a living kidney donor on local TV, radio and social media.",
                "The Vogler Foundation thanked as the funder of the project on our partner page and in our weekly Save One Alert email.",
                "A clear final report on the project: patients featured, media coverage and donor inquiries."],
         ask=("We'd like to ask the foundation to consider a $5,000 grant for this New York project. We plan to send the New "
              "York Area Common Application before your January 1 deadline. Is a project like this within your guidelines?")),
    dict(key="05-bearman", org="Herbert Bearman Foundation", short="the Bearman Foundation",
         to="mbearman@comcast.net", source="https://thebearmanfoundation.org/grants/",
         ask_amt="$10,000 grant (June 15 LOI cycle)",
         greeting="Dear Mr. Bearman,",
         subject="Save One Person: a Palm Beach County program for your June LOI cycle",
         why=("The Bearman Foundation funds programs in Palm Beach County. Save One Person is based in South Florida, and "
              "kidney disease hits Palm Beach County families hard; for many of them, a living kidney donor is the best way "
              "off dialysis. We'd like to bring our Save One Alerts to Palm Beach County patients in 2027."),
         gains=["A focused Palm Beach County program: Save One Alerts for local patients who need a living kidney donor, pitched to Palm Beach TV, radio and newspapers.",
                "The foundation thanked as the funder of the program on our partner page, in our press releases and in our weekly Save One Alert email.",
                "A clear one-year report: patients featured, media coverage, donor inquiries and how success was measured."],
         ask=("We'd like to ask the foundation to consider a $10,000 grant for this program. We know the December deadline "
              "has just passed, so we plan to send a two-page letter of intent for the June 15 cycle. Would a program like "
              "this be a fit?")),
    dict(key="06-mineralys", org="Mineralys Therapeutics", short="Mineralys",
         to="media@mineralystx.com", source="https://mineralystx.com/contact",
         ask_amt="$25,000 sponsorship",
         greeting="Dear Mineralys team,",
         subject="Kidney health partnership for 2027: Save One Person",
         why=("Mineralys is focused on hypertension and chronic kidney disease, and high blood pressure is one of the main "
              "reasons people's kidneys fail. Save One Person helps the people at the far end of that road, the ones who "
              "now need a living kidney donor, and we'd love to help more people take care of their kidneys before they get "
              "there. If this email should go to someone else, I'd be grateful if you could pass it along."),
         gains=["Mineralys as the named partner of a 2027 kidney-health series: short videos and Save One Alerts about blood pressure, kidney health and living kidney donation.",
                "Your company next to hopeful, real stories on TV, radio and social media, at the moment you're building awareness with patients and doctors.",
                "Earned media: Mineralys named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "Ready-made content your team can share, plus a year-end impact report."],
         ask=("We'd like to ask Mineralys to consider a $25,000 sponsorship of Save One Person in 2027. I'd welcome a short "
              "call with our team to talk about what would be most useful to you.")),
    dict(key="07-cityblock", org="Cityblock Health", short="Cityblock",
         to="press@cityblock.com", source="https://www.cityblock.com/press",
         ask_amt="$25,000 sponsorship",
         greeting="Dear Cityblock team,",
         subject="Brooklyn to Brooklyn: a living kidney donor partnership with Save One Person",
         why=("Cityblock cares for New Yorkers on Medicaid with complex health needs, and many of them live with diabetes, "
              "high blood pressure and kidney disease. Save One Person was born in New York, and the people we help are "
              "often exactly the members you serve: people who need a living kidney donor and don't know where to start. "
              "If this should go to your community or partnerships team, I'd be grateful if you could pass it along."),
         gains=["Cityblock as the named partner of our 2027 New York Save One Alerts, showing your neighbors that Cityblock shows up for them.",
                "Practical help for your members and care teams: plain-language living donation facts and our free Save One Alert stories to share.",
                "Earned media: Cityblock named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "A year-end impact report you can share with your plan partners and employees."],
         ask=("We'd like to ask Cityblock to consider a $25,000 sponsorship of Save One Person in 2027. I'd welcome a short "
              "call with our team.")),
    dict(key="08-zocdoc", org="Zocdoc", short="Zocdoc",
         to="press@zocdoc.com", source="https://www.zocdoc.com/about/press/",
         ask_amt="$25,000 sponsorship",
         greeting="Dear Zocdoc team,",
         subject="Helping patients find the right match: a partnership idea from Save One Person",
         why=("Zocdoc helps patients find the right doctor. Save One Person helps patients find something even harder to find: "
              "a living kidney donor. We're both New York organizations built on the same idea, that the right match can change "
              "someone's life. If this should go to someone else on your team, I'd be grateful if you could pass it along."),
         gains=["Zocdoc as the named partner of our 2027 Save One Alerts: a feel-good story your brand can share, with real people finding real help.",
                "A natural health message for your users: get your kidneys checked, and learn how living donation works.",
                "Earned media: Zocdoc named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "Employee pride, plus a year-end impact report."],
         ask=("We'd like to ask Zocdoc to consider a $25,000 sponsorship of Save One Person in 2027. I'd welcome a short call "
              "with our team.")),
    dict(key="09-teladoc", org="Teladoc Health", short="Teladoc Health",
         to="pr@teladochealth.com", source="https://www.teladochealth.com/newsroom/press/teladoc-health-launches-enhanced-24-7-care-service",
         ask_amt="$25,000 sponsorship",
         greeting="Dear Teladoc Health team,",
         subject="From Purchase, NY: a kidney health partnership with Save One Person",
         why=("Teladoc Health helps millions of people manage diabetes and high blood pressure, the two biggest reasons people's "
              "kidneys fail, and you've shown up for Florida families after storms with free virtual care. Save One Person works "
              "in New York and Florida too, helping people whose kidneys have already failed find a living kidney donor. "
              "If this should go to your community or partnerships team, I'd be grateful if you could pass it along."),
         gains=["Teladoc Health as the named partner of a 2027 kidney-health series: Save One Alerts and short videos on blood pressure, diabetes, kidney health and living kidney donation.",
                "Your brand next to hopeful, real stories on TV, radio and social media in New York and Florida.",
                "Earned media: Teladoc Health named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "Employee pride, plus a year-end impact report."],
         ask=("We'd like to ask Teladoc Health to consider a $25,000 sponsorship of Save One Person in 2027. I'd welcome a "
              "short call with our team.")),
]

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
    gname = L["short"][4:] if L["short"].startswith("the ") else L["short"]
    gains = L["gains"]
    gains_html = "".join(f'<li style="margin-bottom:6px">{e(g)}</li>' for g in gains)
    body_html = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">
<p style="margin:0 0 16px 0"><img src="cid:att0" width="220" alt="Save One Person"></p>
<p {P}>{e(L['greeting'])}</p>
<p {P}>{e(L['why'])}</p>
<p {P}>{e(INTRO)}</p>
<p style="margin:18px 0 6px 0;font-weight:bold;color:#0f2a4a">What {e(gname)} gains by partnering with us</p>
<ul style="margin:0 0 14px 18px;padding:0">{gains_html}</ul>
<p {P}>{e(L['ask'])}</p>
<p {P}>You can see our partners and how partnerships work at <a href="{PARTNERS}" {A}>saveonepersonnow.org/partners</a>.</p>
<p {P}>Thank you for considering it. And if this isn&#39;t a fit, just reply &quot;no thanks&quot; and you won&#39;t hear from us again.</p>
<p style="margin:0">Warmly,<br>Lauren</p>
{FOOTER_HTML}</div>"""
    gains_txt = "\n".join(f"- {g}" for g in gains)
    body_txt = f"""{L['greeting']}

{L['why']}

{INTRO}

What {gname} gains by partnering with us
{gains_txt}

{L['ask']}

You can see our partners and how partnerships work at {PARTNERS}

Thank you for considering it. And if this isn't a fit, just reply "no thanks" and you won't hear from us again.

Warmly,
Lauren

{FOOTER_TEXT}
"""
    for bad in ["8 lives", "eight lives"]:
        assert bad not in body_txt.lower()
    hp = os.path.join(OUT, L["key"] + ".html"); tp = os.path.join(OUT, L["key"] + ".txt")
    open(hp, "w").write(body_html); open(tp, "w").write(body_txt)
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    manifest.append(dict(key=L["key"], org=L["org"], to=L["to"], subject=L["subject"], source=L["source"], ask=L["ask_amt"],
                         html=f"sha256:{sha(hp)}:{hp}", text=f"sha256:{sha(tp)}:{tp}"))
logo = os.path.join(OUT, "logo-600.png")
json.dump(dict(logo=f"sha256:{hashlib.sha256(open(logo,'rb').read()).hexdigest()}:{logo}", letters=manifest),
          open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
for m in manifest:
    print(m["key"], m["to"]); print(" ", m["html"]); print(" ", m["text"])
print(json.load(open(os.path.join(OUT, "manifest.json")))["logo"])
