"""Build the 10 Tuesday Dec 22, 2026 "3D printing partners" letters (HTML + plain text).
Offer: 3D Innovation Partner, $5,000 for 3 months. Large companies (Smith+Nephew, Orthofix, ATEC) also offered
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
    dict(key="01-allele", org="Allele Biotechnology", short="Allele",
         to="info@allelebiotech.com", source="https://www.businesswire.com/news/home/20260113338532/en",
         greeting="Dear Allele Biotechnology team,",
         subject="Allele + Save One Person: the bioprinted liver, and the donors who bridge the gap",
         why=("Your partnership with UC San Diego in ARPA-H's PRINT program, making the stem cells for a patient-specific, "
              "3D bioprinted liver, is aimed at exactly the people we work for every day: patients on the transplant "
              "waiting list. You described more than 12,000 of them in the U.S. each year."),
         gains=["Your name next to the human side of the transplant shortage, in stories people actually share.",
                "A plain-language feature that explains your iPSC and liver-bioprinting work to a general audience, not just scientists."],
         big=False),
    dict(key="02-emulate", org="Emulate", short="Emulate",
         to="PRCommunications@emulatebio.com", source="https://www.businesswire.com/news/home/20251118988510/en/",
         greeting="Dear Emulate communications team,",
         subject="Emulate + Save One Person: Organ-Chips today, living donors today",
         why=("Emulate's Organ-Chips, from the Liver-Chip to the new Brain-Chip R1, are changing how medicine learns "
              "about real human organs. We spend our days on the most human side of that same story: people whose "
              "own organs are failing and who need a living donor now."),
         gains=["Your brand next to real organ-health stories, reaching people far beyond the lab and pharma world.",
                "A short, friendly feature that tells the general public what Organ-Chips are and why they matter."],
         big=False),
    dict(key="03-insphero", org="InSphero", short="InSphero",
         to="rositsa.hadzhipetrova@insphero.com", source="https://www.businesswire.com/news/home/20260520349567/en/",
         greeting="Dear Ms. Hadzhipetrova and the InSphero team,",
         subject="InSphero + Save One Person: 3D tissue science meets living-donor stories",
         why=("InSphero's 3D microtissues help the world test medicines on human-like tissue, and this year's "
              "PhenoVista acquisition brought that work deeper into the U.S. We tell the human side of organ health: "
              "people who need a living donor today, while science like yours builds tomorrow."),
         gains=["A warm U.S. audience for the InSphero name as you grow your American presence.",
                "A plain-language feature that explains 3D microtissues to people outside the lab."],
         big=False),
    dict(key="04-thewell", org="TheWell Bioscience", short="TheWell Bioscience",
         to="info@thewellbio.com", source="https://www.thewellbio.com/company/contact-us",
         greeting="Dear TheWell Bioscience team,",
         subject="TheWell Bioscience + Save One Person: bioinks for tomorrow, living donors for today",
         why=("From VitroGel hydrogels to VitroINK bioinks, TheWell is building the animal origin-free materials "
              "that 3D tissue and bioprinting work depends on, from your base in New Jersey. We work on the other end of "
              "the same dream: people who need a new organ, and the living donors who can save them now."),
         gains=["Your name in front of a broad East Coast audience, next to stories of people who need organs.",
                "A plain-language feature that explains bioinks and 3D cell culture to the public."],
         big=False),
    dict(key="05-viscient", org="Viscient Biosciences", short="Viscient",
         to="info@viscientbio.com", source="https://www.viscientbiosciences.com/copy-of-background-information-1",
         greeting="Dear Viscient Biosciences team,",
         subject="Viscient + Save One Person: 3D human tissue, real human stories",
         why=("Viscient discovers medicines in 3D bioprinted human tissue instead of animal models, starting with "
              "liver disease, and announced the first drug discovered in 3D bioprinted models. We tell the stories "
              "of people whose kidneys and livers are failing and who need a living donor today."),
         gains=["Your name connected to the patients your science is ultimately for.",
                "A plain-language feature that explains drug discovery in 3D bioprinted tissue to the public."],
         big=False),
    dict(key="06-carcinotech", org="Carcinotech", short="Carcinotech",
         to="nick@freerconsultancy.com", source="https://www.businesswire.com/news/home/20240130049247/en/MedTech-startup-Carcinotech-raises-5.3m-to-develop-3D-printed-micro-tumor-technology",
         greeting="Dear Nick, and the Carcinotech team,",
         subject="For Carcinotech: a U.S. partnership with Save One Person",
         why=("Carcinotech 3D prints micro-tumors from patients' own cells so medicines can be tested faster and more "
              "ethically, and you've been growing into North America. We'd like to introduce your work to a U.S. "
              "audience that cares deeply about medical breakthroughs: the people who follow our organ-donor stories."),
         gains=["A warm U.S. audience for the Carcinotech name as you expand in North America.",
                "A plain-language feature that explains 3D-printed patient tumors to the public."],
         big=False),
    dict(key="07-nexxt-spine", org="Nexxt Spine", short="Nexxt Spine",
         to="Info@NexxtSpine.com", source="https://www.newswire.com/news/nexxt-spine-announces-early-significant-clinical-evidence-results-and-21767982",
         greeting="Dear Nexxt Spine team,",
         subject="Nexxt Spine + Save One Person: 3D-printed titanium, and the future of organ health",
         why=("Nexxt Spine's 3D-printed porous titanium MATRIXX implants, and the clinical study you ran comparing "
              "them with PEEK, show how 3D printing is already helping patients today. We'd love to feature that "
              "kind of real-world 3D progress alongside our stories of people who need a living organ donor."),
         gains=["Your brand in front of patients and families, not only surgeons.",
                "A plain-language feature that shows what 3D-printed titanium does for real patients."],
         big=False),
    dict(key="08-smith-nephew", org="Smith+Nephew", short="Smith+Nephew",
         to="gina.kamler@smith-nephew.com", source="https://finviz.com/news/394178/natural-design-amplified-smithnephew-announces-fda-510k-clearance-and-first-surgical-cases-of-landmark-total-knee-system",
         greeting="Dear Ms. Kamler,",
         subject="Smith+Nephew + Save One Person: a 2027 partnership on the future of organ health",
         why=("This September Smith+Nephew announced FDA clearance and first cases for your new total knee system, "
              "with a fully 3D-printed femoral component using CONCELOC technology. That is 3D printing helping "
              "people today, and it's the kind of story we'd love to tell next to our weekly stories of people who "
              "need a living organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching families, not only surgeons.",
                "A plain-language feature that shows the public what 3D-printed implants do for real patients."],
         big=True),
    dict(key="09-orthofix", org="Orthofix", short="Orthofix",
         to="DeniseLandry@Orthofix.com", source="https://www.businesswire.com/news/home/20240709682923/en",
         greeting="Dear Ms. Landry,",
         subject="Orthofix + Save One Person: a 2027 partnership on the future of organ health",
         why=("Orthofix has brought 3D printing into everyday spine care, from the 3D-printed FORZA Titanium spacers "
              "to the WaveForm A interbody. We'd love to show that real-world 3D progress to the people who follow "
              "our weekly stories of patients who need a living organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching patients and families, not only surgeons.",
                "A plain-language feature that explains what 3D-printed spine implants do for real patients."],
         big=True),
    dict(key="10-atec", org="ATEC (Alphatec Spine)", short="ATEC",
         to="investorrelations@atecspine.com", source="https://www.businesswire.com/news/home/20260715285345/en/",
         greeting="Dear Mr. Judd and the ATEC team,",
         subject="ATEC + Save One Person: a 2027 partnership on the future of organ health",
         why=("ATEC's IdentiTi porous titanium implants are a great example of 3D printing helping patients right "
              "now. I'm writing to you as ATEC's listed investor and media contact, with a partnership idea for "
              "your communications team: pairing that 3D story with our weekly stories of people who need a living "
              "organ donor."),
         gains=["Your brand next to life-saving stories people share, reaching patients and families, not only surgeons.",
                "A plain-language feature that explains what 3D-printed implants do for real patients."],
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
