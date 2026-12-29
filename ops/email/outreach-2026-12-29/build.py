"""Build the 10 Tuesday Dec 29, 2026 "3D printing partners" letters (HTML + plain text).
Offer: 3D Innovation Partner, $5,000 for 3 months. Large companies (Medacta, Exactech, Solventum, Straumann, TRUMPF, Colibrium, J&J MedTech) also offered
the $25,000 Presenting Sponsorship (ops/sponsorship-tiers.md). Money ask, so NO patient link."""
import html, json, os, hashlib

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.saveonepersonnow.org"
PARTNERS = "https://www.saveonepersonnow.org/partners"

INTRO = ("Save One Person is a 501(c)(3) nonprofit that uses the media to help people find a living organ donor "
         "or a medical miracle. We started in New York (I'm now based in Miami), and our work has been covered by "
         "PIX11, NY1, FOX 5 and 1010 WINS, and I was a guest on the Tony Robbins Podcast.")
STORY = ("Our message is simple: until printed organs are here, living donors save lives today. Every week our "
         "Save One Alert email tells the story of one real person who needs a living donor, and we'd like to pair "
         "that urgency with the hope your work represents.")

OFFER_5K = [
    "Your logo and a short \"Building the Future of Organ Health\" feature about your 3D work in 3 issues of our weekly Save One Alert (one per month)",
    "A thank-you post about your company on Save One Person's Instagram, Facebook and TikTok",
    "Your logo on our Partners page (saveonepersonnow.org/partners)",
]
OFFER_25K = ("For a bigger footprint, our Presenting Sponsorship ($25,000 for one year) adds your logo and link on our "
             "homepage and Partners page for 12 months, \"presented by\" credit on our Person of the Week videos and "
             "posts, your logo in every weekly Save One Alert, a campaign named for you, and a thank-you announcement "
             "across all our channels.")

GAINS_COMMON = [
    "A ready-made, co-branded story your employees and customers will be proud to share.",
    "Earned media: we'd name you as a partner in our press releases and pitches to about 16,000 media contacts.",
    "A year-end impact report you can use with your team, board and community.",
]

LETTERS = [
    dict(key="01-xilloc", org="Xilloc Medical", short="Xilloc",
         to="info@xilloc.com", source="https://www.xilloc.com/about-us/",
         greeting="Dear Xilloc Medical team,",
         subject="Xilloc + Save One Person: patient-specific 3D implants and the future of organ health",
         why=("Xilloc designs and 3D prints patient-specific implants, and earning EU MDR Class III certification from "
              "TÜV SÜD in 2025 shows how far personalized 3D medicine has come. We work on the most human side of the "
              "same future: people whose organs are failing and who need a living donor now."),
         gains=["A warm U.S. audience for the Xilloc name, next to life-saving stories people share.",
                "A plain-language feature that explains patient-specific 3D implants to the public, not just surgeons."],
         big=False),
    dict(key="02-mighty-oak", org="Mighty Oak Medical", short="Mighty Oak Medical",
         to="info@mightyoakmedical.com", source="https://mightyoakmedical.com/firefly",
         greeting="Dear Mighty Oak Medical team,",
         subject="Mighty Oak Medical + Save One Person: 3D-printed FIREFLY guides and the future of organ health",
         why=("Congratulations on this year's FDA clearance for the FIREFLY Pedicle Screw Navigation Guide with your "
              "\"No-Dose\" option. Patient-specific 3D-printed guides are a great example of 3D printing helping "
              "people today, and we'd love to tell that story next to our weekly stories of people who need a living "
              "organ donor."),
         gains=["Your brand in front of patients and families, not only spine surgeons.",
                "A plain-language feature that explains how a 3D-printed guide made for one patient makes surgery safer."],
         big=False),
    dict(key="03-medacta", org="Medacta", short="Medacta",
         to="info@medacta.ch", source="https://www.webdisclosure.com/press-release/medacta-group-sa-acquires-parcus-medical-to-accelerate-expansion-in-sportsmed-EYPg3IvDWGg",
         greeting="Dear Medacta team,",
         subject="Medacta + Save One Person: a 2027 partnership on the future of organ health",
         why=("Medacta's MectaLIF 3D Metal cage, additively manufactured in titanium and cleared by the FDA in 2025, "
              "is 3D printing helping patients right now. As Medacta keeps growing in the U.S., we'd love to pair that "
              "story with our weekly stories of people who need a living organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching U.S. patients and families.",
                "A plain-language feature that shows what 3D-printed implants do for real patients."],
         big=True),
    dict(key="04-spineart", org="Spineart", short="Spineart",
         to="press@spineart.com", source="https://prnewswire.com/news-releases/spineart-announces-full-market-launch-of-scarlet-ac-ti-secured-anterior-cervical-cage-in-the-us-302473824.html",
         greeting="Dear Spineart press team,",
         subject="Spineart + Save One Person: Ti-LIFE 3D printing and the future of organ health",
         why=("Spineart's full U.S. launch of the SCARLET AC-Ti cage, built with your Ti-LIFE additive process for a "
              "porous, bone-like structure, is a strong example of 3D printing helping patients today. We'd love to "
              "share that kind of progress with the people who follow our living-donor stories."),
         gains=["A warm U.S. audience for the Spineart name as you grow in America.",
                "A plain-language feature that explains 3D-printed titanium implants to patients and families."],
         big=False),
    dict(key="05-exactech", org="Exactech", short="Exactech",
         to="media@exac.com", source="https://www.exac.com/news",
         greeting="Dear Exactech media team,",
         subject="Exactech + Save One Person: a 2027 partnership on the future of organ health",
         why=("Exactech's 3D-printed tibial implants for total ankle replacement show how 3D printing is already "
              "changing everyday care. Exactech is a Florida company, and so are we today, so we'd especially "
              "love to tell that story to Florida families alongside our weekly stories of people who need a living "
              "organ donor."),
         gains=["Hometown goodwill: your Florida brand next to life-saving stories Floridians share.",
                "A plain-language feature that shows what 3D-printed implants do for real patients."],
         big=True),
    dict(key="06-solventum", org="Solventum", short="Solventum",
         to="news@solventum.com", source="https://news.solventum.com/2025-10-21-Solventum-Appoints-Heather-Knight-as-Chief-Commercial-Officer",
         greeting="Dear Solventum communications team,",
         subject="Solventum + Save One Person: a 2027 partnership on the future of organ health",
         why=("Solventum's partnership with SprintRay to bring permanent, same-day 3D-printed crowns to dental chairs "
              "is 3D printing changing care right now. We'd love to pair that kind of progress with our weekly "
              "stories of people who need a living organ donor, the most human side of health care."),
         gains=["Your new brand next to life-saving stories people share, reaching families, not only clinicians.",
                "A plain-language feature that shows the public what 3D printing already does for patients."],
         big=True),
    dict(key="07-straumann", org="Straumann Group", short="Straumann",
         to="corporate.communication@straumann.com", source="https://www.straumann.com/content/dam/data/media-release/en/2025/3d40e073-d5ab-441f-b468-17feb328b077/20251029_StraumannGroup_Media_Release_Ortho_Transformation_Partnerships_EN.pdf",
         greeting="Dear Straumann Group corporate communications team,",
         subject="Straumann + Save One Person: a 2027 partnership on the future of organ health",
         why=("With Straumann Signature Midas, Straumann is bringing chairside 3D printing to dentists' offices: "
              "3D printing helping people today. We'd love to pair that story with our weekly stories of people who "
              "need a living organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching U.S. families.",
                "A plain-language feature that shows the public what chairside 3D printing means for patients."],
         big=True),
    dict(key="08-trumpf", org="TRUMPF", short="TRUMPF",
         to="gabriel.pankow@trumpf.com", source="https://trumpf.com/en_US/landing-pages/global/ids-international-dental-show",
         greeting="Dear Mr. Pankow,",
         subject="TRUMPF + Save One Person: a 2027 partnership on the future of organ health",
         why=("TRUMPF's TruPrint 1000, which can print up to 64 individual dental abutments on one preform, shows how "
              "metal 3D printing is already serving patients. You're listed as TRUMPF's press contact, so I'm writing "
              "with a partnership idea: pairing that medical 3D story with our weekly stories of people who need a "
              "living organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching patients and families in the U.S.",
                "A plain-language feature that shows the human side of medical metal 3D printing."],
         big=True),
    dict(key="09-colibrium", org="Colibrium Additive (GE Aerospace)", short="Colibrium Additive",
         to="sebastian.tacke@ge.com", source="https://www.geaerospace.com/news/press-releases/colibrium-additive-awarded-naval-air-systems-command-contract-advance-metal-additive",
         greeting="Dear Mr. Tacke,",
         subject="Colibrium Additive + Save One Person: a 2027 partnership on the future of organ health",
         why=("Colibrium Additive's Spectra M electron-beam printer was built to help orthopedic implant makers "
              "produce implants at lower cost per part. You're listed as Colibrium's media contact, so I'm writing "
              "with a partnership idea: telling that medical side of your work next to our weekly stories of people "
              "who need a living organ donor."),
         gains=["Your brand next to life-saving stories people share, showing the human side of additive manufacturing.",
                "A plain-language feature that explains how 3D-printed implants reach real patients."],
         big=True),
    dict(key="10-jnj-medtech", org="Johnson & Johnson MedTech (DePuy Synthes)", short="Johnson & Johnson MedTech",
         to="ldiazmac@its.jnj.com", source="https://www.jnj.com/media-center/press-releases/depuy-synthes-showcases-next-generation-trauma-innovations-at-ota-2026",
         greeting="Dear DePuy Synthes media team,",
         subject="J&J MedTech + Save One Person: a 2027 partnership on the future of organ health",
         why=("DePuy Synthes was early to patient-specific 3D-printed titanium cranio-facial implants, through its "
              "agreement with Materialise. That is 3D printing helping people today. You're listed as the media "
              "contact on DePuy Synthes' OTA 2026 release, so I'm writing with a partnership idea for your team: "
              "pairing that 3D story with our weekly stories of people who need a living organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching patients and families, not only surgeons.",
                "A plain-language feature that shows what 3D-printed implants do for real patients."],
         big=True),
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
    s = L["short"]
    gains = L["gains"] + GAINS_COMMON
    ask = (f"I'd like to invite {s} to become a 3D Innovation Partner of Save One Person: $5,000 for 3 months. "
           "It includes:")
    after = ("Your gift is tax-deductible (Save One Person is a 501(c)(3), EIN 84-4214447).")
    gains_html = "".join(f'<li style="margin-bottom:6px">{e(g)}</li>' for g in gains)
    offer_html = "".join(f'<li style="margin-bottom:6px">{e(o)}</li>' for o in OFFER_5K)
    big_html = f'<p {P}>{e(OFFER_25K)}</p>' if L["big"] else ""
    body_html = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">
<p style="margin:0 0 16px 0"><img src="cid:att0" width="220" alt="Save One Person"></p>
<p {P}>{e(L['greeting'])}</p>
<p {P}>{e(L['why'])}</p>
<p {P}>{e(INTRO)}</p>
<p {P}>{e(STORY)}</p>
<p style="margin:18px 0 6px 0;font-weight:bold;color:#0f2a4a">What {e(s)} gains</p>
<ul style="margin:0 0 14px 18px;padding:0">{gains_html}</ul>
<p {P}>{e(ask)}</p>
<ul style="margin:0 0 14px 18px;padding:0">{offer_html}</ul>
{big_html}<p {P}>{e(after)} You can see our work at <a href="{SITE}" {A}>saveonepersonnow.org</a> and our partners at <a href="{PARTNERS}" {A}>saveonepersonnow.org/partners</a>.</p>
<p {P}>If it's easier to talk it through, I'd be glad to set up a 15-minute call at a time that works for you.</p>
<p {P}>And if this isn't a fit, just reply &quot;no thanks&quot; and you won&#39;t hear from us again.</p>
<p style="margin:0">Warmly,<br>Lauren</p>
{FOOTER_HTML}</div>"""
    gains_txt = "\n".join(f"- {g}" for g in gains)
    offer_txt = "\n".join(f"- {o}" for o in OFFER_5K)
    big_txt = f"\n{OFFER_25K}\n" if L["big"] else ""
    body_txt = f"""{L['greeting']}

{L['why']}

{INTRO}

{STORY}

What {s} gains
{gains_txt}

{ask}
{offer_txt}
{big_txt}
{after} You can see our work at {SITE} and our partners at {PARTNERS}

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
print(len(manifest), "letters")
