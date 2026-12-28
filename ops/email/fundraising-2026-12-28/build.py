"""Build the Monday Dec 28, 2026 weekly fundraising pitches (HTML + plain text) for Gmail DRAFTS.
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
    dict(key="01-minimed", org="MiniMed", short="MiniMed",
         to="rs.diabetesgrantsanddonations@medtronic.com", source="https://www.professional.minimed.com/en-us/home/grants-donations (application is a Microsoft Form linked there)",
         ask_amt="$15,000 public-education grant",
         greeting="Dear MiniMed Grants & Donations team,",
         subject="Public education grant inquiry: from diabetes to kidney failure, and how a living kidney donor helps",
         why=("Congratulations on MiniMed's first months as a standalone company. Your Grants & Donations program supports "
              "public education programs and patient groups, and diabetes is the number one reason people's kidneys fail. "
              "Many of the people Save One Person helps lived with diabetes for years before they needed a living kidney donor. "
              "We would love to help people with diabetes protect their kidneys long before it gets that far."),
         gains=["MiniMed as the named sponsor of a 2027 public-education series: short videos and Save One Alerts on diabetes, kidney health, early testing and living kidney donation.",
                "A new company's name next to hopeful, real stories on TV, radio and social media, building trust with the diabetes community as MiniMed starts its own giving.",
                "Earned media: MiniMed named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "A year-end report with reach and response numbers for your team."],
         ask=("We'd like to ask MiniMed to consider a $15,000 public-education grant to Save One Person for this 2027 series. "
              "We'll complete your online application with our W-9 and Form 990; I'm writing first to make sure a program like "
              "this is a fit, and to ask whether there is a deadline we should aim for.")),
    dict(key="02-biogen", org="Biogen", short="Biogen",
         to="grantsandgiving@biogen.com", source="https://grantsandgiving.biogen.com/en/us/grants.html (portal https://biogengrantsandgiving.biogen.com/; next Patient Education window Jan 1-31, 2027)",
         ask_amt="$25,000 Patient Education grant (Jan 2027 window)",
         greeting="Dear Biogen Grants & Giving team,",
         subject="Patient Education grant (nephrology): helping kidney patients understand living donation",
         why=("Nephrology is now one of Biogen's North America patient-education areas, with EMPAVELI for C3G and IC-MPGN and "
              "your work on antibody-mediated rejection in kidney transplant. People with these kidney diseases often end up "
              "needing a transplant, and a living kidney donor is usually their best option. Explaining that clearly, through "
              "real stories, is what Save One Person does. (We wrote to the Apellis media team in early December; this note is "
              "about your Patient Education grants.)"),
         gains=["Biogen as the named supporter of a 2027 kidney patient-education series: Save One Alerts and short videos on rare kidney disease, transplant and living kidney donation, in plain language.",
                "Your name next to hopeful stories on TV, radio and social media, reaching patients and families at the moment they are learning about transplant.",
                "Recognition in our press releases and pitches to about 16,000 media contacts, on our partner page and in our weekly Save One Alert email, within your compliance rules.",
                "A final report with reach and response numbers."],
         ask=("We plan to apply for a $25,000 Patient Education grant during your January 1-31, 2027 window. Before we do, "
              "could you confirm that an independent living-donor education program like this fits the nephrology area? "
              "We'll follow every requirement in your guidelines.")),
    dict(key="03-xeris", org="Xeris Biopharma", short="Xeris",
         to="xerisgrants@xerispharma.com", source="https://www.xerispharma.com/about-us/medical-affairs",
         ask_amt="$10,000 independent education grant",
         greeting="Dear Xeris Medical Affairs team,",
         subject="Independent patient education grant inquiry: diabetes, kidney health and living donation",
         why=("Congratulations on Xeris's record 2025. Your medical affairs team supports independent education for patients, "
              "and people with diabetes are the largest group who end up with kidney failure. Save One Person helps people "
              "whose kidneys have already failed find a living kidney donor, and we want to reach people with diabetes much "
              "earlier, with honest, practical education."),
         gains=["Xeris as a named supporter of an independent 2027 patient-education series on diabetes complications, kidney health and living kidney donation.",
                "Your name next to real, hopeful stories on TV, radio and social media, within your rules for independent education.",
                "Recognition in our press releases, on our partner page and in our weekly Save One Alert email.",
                "A final report with reach and response numbers."],
         ask=("We'd like to ask Xeris to consider a $10,000 independent education grant to Save One Person for this series. "
              "Could you tell us how to submit a formal request, and whether patient-education programs from a nonprofit are "
              "eligible?")),
    dict(key="04-security-first", org="Security First Insurance", short="Security First",
         to="SFCares@SecurityFirstFlorida.com", source="https://securityfirstflorida.com/about/community-involvement ('Share a Cause' button)",
         ask_amt="$10,000 sponsorship",
         greeting="Dear Security First CARE team,",
         subject="Sharing a cause: Florida families searching for a living kidney donor",
         why=("Security First protects Florida families and gives back to Florida nonprofits that strengthen families and "
              "communities. We loved reading how your interns rallied the whole company for Florida Giving Gardens this summer. "
              "Save One Person is a Florida-based nonprofit (we started in New York and are now in Miami) that helps families "
              "do something very hard: find a living kidney donor for someone they love."),
         gains=["Security First as the named sponsor of our 2027 Florida Families Save One Alerts: real Florida patients, and how neighbors can help.",
                "A powerful community story: a Florida insurer that protects homes helping protect the people inside them.",
                "Earned media: Security First named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "A ready-made employee story to share, plus a year-end impact report."],
         ask=("We'd like to ask Security First to consider a $10,000 sponsorship of Save One Person's 2027 Florida Families "
              "Save One Alerts. I'd welcome a short call with your team.")),
    dict(key="05-vystar", org="VyStar Credit Union", short="VyStar",
         to="sponsorship@vystarcu.org", source="https://vystarcu.org/who-we-are/our-community/sponsorships (applications via cybergrants.com/vystar)",
         ask_amt="$10,000 2027 sponsorship",
         greeting="Dear VyStar Sponsorship team,",
         subject="2027 sponsorship question: living kidney donor awareness for North and Central Florida",
         why=("VyStar invests in community building across North and Central Florida, and your 2027 sponsorship requests are now "
              "open. Kidney disease touches thousands of families in Jacksonville and Orlando, and for many of them a living "
              "kidney donor is the best way off dialysis. Save One Person is a Florida nonprofit that helps those families tell "
              "their story and find a donor."),
         gains=["VyStar as the named sponsor of 2027 Save One Alerts for North and Central Florida patients, pitched to Jacksonville and Orlando TV, radio and newspapers.",
                "Your members' own neighbors at the center of hopeful, life-saving stories.",
                "Earned media: VyStar named in our press releases and pitches to about 16,000 media contacts, and thanked on our social channels and in our weekly Save One Alert email.",
                "A year-end impact report you can share with members and employees."],
         ask=("We'd like to ask VyStar to consider a $10,000 sponsorship of this 2027 program. We'll send a full sponsorship "
              "packet with our W-9 through your application site; could you tell us whether an awareness campaign (not a "
              "single event) is eligible?")),
    dict(key="06-cf-tampa-bay", org="Community Foundation Tampa Bay", short="the Community Foundation Tampa Bay",
         to="info@cftampabay.org", source="https://www.cftampabay.org/annual-competitive-grants (portal grantinterface.com, urlkey=cftampabay; due Jan 8, 2027)",
         ask_amt="$25,000 Annual Competitive Grant (due Jan 8)",
         greeting="Dear Community Foundation Tampa Bay team,",
         subject="Annual Competitive Grants question: a Tampa Bay living kidney donor awareness project",
         why=("Congratulations on a record 2026 grant cycle. Your Physical Health and Mental Wellbeing focus area funds "
              "educational and awareness programs, and Tampa Bay is home to some of Florida's busiest transplant centers. "
              "Many patients there need a living kidney donor, and most families have no idea how to find one."),
         gains=["A specific Tampa Bay project: 2027 Save One Alerts for patients in Hillsborough, Pinellas, Pasco, Hernando and Citrus counties, pitched to Tampa Bay TV, radio and newspapers, with plain-language living donation facts.",
                "The Foundation thanked as the funder on our partner page, in our press releases and in our weekly Save One Alert email.",
                "A clear final report: patients featured, media coverage and donor inquiries from Tampa Bay."],
         ask=("We'd like to apply for a $25,000 Annual Competitive Grant for this project before the January 8 deadline. "
              "Your FAQ says headquarters location doesn't matter if the program serves your five counties; could you "
              "confirm that a media-based awareness project like this would be eligible?")),
    dict(key="07-cf-sarasota", org="Community Foundation of Sarasota County", short="the Community Foundation of Sarasota County",
         to="info@cfsarasota.org", source="https://www.cfsarasota.org/Grants-Over-10-000 (portal cfsarasotagrants.communityforce.com; rolling reviews Feb 1, Apr 1, Sep 1, Nov 1)",
         ask_amt="$25,000 grant (Feb 1 review)",
         greeting="Dear Community Foundation of Sarasota County team,",
         subject="Grants over $10,000: removing a barrier to care for Sarasota and Manatee kidney patients",
         why=("Your grants give priority to projects that remove barriers to health care. For a person with kidney failure, "
              "one of the biggest barriers is simply not knowing how to ask for a living kidney donor. Save One Person, a "
              "Florida nonprofit, helps families in that position tell their story through local media and find a donor."),
         gains=["A local project: 2027 Save One Alerts for patients in Sarasota, Manatee, Charlotte and DeSoto counties, pitched to local TV, radio and newspapers, with plain-language living donation facts.",
                "The Foundation thanked as the funder on our partner page, in our press releases and in our weekly Save One Alert email.",
                "A clear final report: patients featured, media coverage and donor inquiries."],
         ask=("We'd like to apply for a $25,000 grant for this project in your February 1 review. Before we set up our "
              "profile, could you tell us whether a project like this fits your health priorities?")),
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
