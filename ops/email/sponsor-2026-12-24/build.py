"""Build the Dec 24, 2026 Thursday sponsor letters (HTML + plain text) for Lauren's OK."""
import html, json, pathlib, re

HERE = pathlib.Path(__file__).parent
FOOTER = (HERE.parent / "signature.html").read_text()
PARTNERS = "https://www.saveonepersonnow.org/partners"

PLAIN_FOOTER = """Lauren Finkelstein, Founder
Save One Person · https://www.saveonepersonnow.org

IN THE MEDIA
FOX 5 Good Day New York: our Save One Alert for mom Elaine DeLeon: https://www.saveonepersonnow.org/media/fox-covers-save-one-alert-for-mommy-in-search-of-kidney-elaine-deleon
The Tony Robbins Podcast, "The Gift of Gratitude": https://www.saveonepersonnow.org/media/tony-robbins-podcast-features-founder-of-save-one-person-the-gift-of-g
ShoutoutMiami, Meet the Founder of Save One Person: https://www.saveonepersonnow.org/media/meet-the-founder-of-save-one-person
1010 WINS, NYC's Top 50 Heroes: https://www.saveonepersonnow.org/media/nycs-top-50-heroes-1010-wins-features-lauren-finkelstein
Also seen on PIX11 and NY1 News. All media: https://www.saveonepersonnow.org/media"""

# Each letter: paragraphs before gains, gains bullets, ask paragraph, closing paragraph.
# "{P}" marks where the Partners page link goes.
L = [
 dict(key="icu", company="ICU Medical", to="donationandgrantrequests@icumed.com",
  subject="ICU Medical as Save One Person's 2027 Presenting Sponsor ($25,000)",
  greet="Dear ICU Medical Donations team,",
  intro=["Your donations page invites charities to share their mission, so here is ours. Save One Person, a 501(c)(3) started in New York and now based in Miami, tells the stories of people who need a living kidney donor on TV, radio and social media, so the right stranger can step forward. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["Your name beside hopeful stories from the hospital world your products serve",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content your employees will share, plus a year-end impact report"],
  ask="I would like to invite ICU Medical to be our $25,000 Presenting Sponsor for 2027. That includes your logo on our {P} and homepage for a year, \"Presented by ICU Medical\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and thank-yous across our channels.",
  close="I will gladly send our 501(c)(3) letter and mission statement with your request form. Could we talk briefly in January?"),
 dict(key="cormedix", company="CorMedix Therapeutics", to="pr@cormedix.com",
  subject="CorMedix and Save One Person: a 2027 partnership for dialysis patients",
  greet="Dear Ms. Berry,",
  intro=["DefenCath protects people on hemodialysis, and many of the people Save One Person helps are on dialysis while they search for a living kidney donor. As DefenCath reaches more patients in 2027, we see a natural partnership.",
         "Save One Person, a 501(c)(3) based in Miami, shares these patients' stories on TV, radio and social media. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["Your name next to hopeful stories from the dialysis community you serve",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content and a year-end impact report (sponsors never choose patients or appear in medical content)"],
  ask="I am inviting CorMedix to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for 12 months, \"Presented by CorMedix\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and a thank-you across our channels.",
  close="If someone else handles partnerships, please pass this along. Could we find time for a short call?"),
 dict(key="embecta", company="embecta", to="media.relations@embecta.com",
  subject="embecta and Save One Person: from diabetes care to a second chance at life",
  greet="Dear Mr. Glazar,",
  intro=["Diabetes is the leading cause of kidney failure, and embecta's World Diabetes Day commitment to Direct Relief and your Safety Net Support Program show how seriously you take the whole patient journey.",
         "Save One Person, a 501(c)(3) started in New York and now based in Miami, helps people at the far end of that journey find a living kidney donor through TV, radio and social media. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["Your brand alongside real stories of hope that people share",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content for your teams and a year-end impact report"],
  ask="I would like to invite embecta to be our $25,000 Presenting Sponsor for 2027. It includes your logo on our {P} and homepage for a year, \"Presented by embecta\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and a thank-you across our channels.",
  close="Would you share this with the right colleague, or join me for a short call in January?"),
 dict(key="hsbc", company="HSBC Bank USA", to="cassandra.osei@us.hsbc.com",
  subject="HSBC in New York and Miami: a 2027 partnership with Save One Person",
  greet="Dear Ms. Osei,",
  intro=["HSBC Bank USA's recent $4 million commitment named both New York City and Miami. Those are our two cities too: Save One Person started in New York and is now based in Miami.",
         "We are a 501(c)(3) that tells the stories of people who need a living kidney donor on TV, radio and social media, so the right person can step forward. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["HSBC's name on life-saving stories in New York and South Florida",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Content for your clients and teams, plus a year-end impact report"],
  ask="I would like to invite HSBC Bank USA to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by HSBC\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and thank-yous across our channels.",
  close="Could you pass this to your philanthropy colleagues, or join me for a short call?"),
 dict(key="hasbro", company="Hasbro", to="communications@hasbro.com",
  subject="Hasbro and Save One Person: a 2027 presenting sponsorship built on joy",
  greet="Dear Ms. Hodes,",
  intro=["Congratulations on 2026: about $18 million in giving, more than $10 million to Extra Life since 2013, and Hasbro as presenting sponsor of the Heroes Ball for Hasbro Children's.",
         "Save One Person, a 501(c)(3) started in New York and now based in Miami, brings a different joy: helping people find a living kidney donor by sharing their stories on TV, radio and social media. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["Hasbro's name on stories that end with a second chance at life",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Content your Global Day of Joy volunteers will share, and an impact report"],
  ask="I would like to invite Hasbro to be our $25,000 Presenting Sponsor for 2027. That includes your logo on our {P} and homepage for a year, \"Presented by Hasbro\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and thank-yous across our channels.",
  close="Could you share this with your social impact team, or join a short call?"),
 dict(key="ufhealth", company="UF Health", to="pwesner@ufl.edu",
  subject="UF Health and Save One Person: more living kidney donors for Florida",
  greet="Dear Peyton Wesner,",
  intro=["UF Health's kidney program ranking first in the nation for one-year graft survival, and your three-pair living kidney exchange this spring, are exactly the kind of news Florida families need to hear.",
         "Save One Person, a 501(c)(3) based in Miami, helps people find living kidney donors by telling their stories on TV, radio and social media. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["UF Health's name on stories that inspire Floridians to become living donors",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Ready-made content for your teams and a year-end impact report"],
  ask="I would like to invite UF Health to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by UF Health\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and a thank-you across our channels.",
  close="Could you share this with the right leader, or join a short call in January?"),
 dict(key="medstar", company="MedStar Health", to="ryan.m.miller2@medstar.net",
  subject="MedStar Georgetown and Save One Person: a 2027 living-donor partnership",
  greet="Dear Mr. Miller,",
  intro=["MedStar Georgetown Transplant Institute performed 410 kidney transplants in 2024, 80 from living donors. Many living donors start by hearing one person's story.",
         "That is what Save One Person does. We are a 501(c)(3), started in New York and now based in Miami, that shares the stories of people who need a living kidney donor on TV, radio and social media. Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."],
  gains=["MedStar's name on stories that move people to become living donors",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content for your teams and a year-end impact report"],
  ask="I would like to invite MedStar Health to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by MedStar Health\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and a thank-you across our channels.",
  close="Could you pass this to the right colleague, or join me for a short call?"),
]

out = {}
for d in L:
    c = d["company"]
    gh = f"What {c} gains by partnering with us"
    # HTML
    p = lambda t: f'<p style="margin:0 0 14px 0;">{t}</p>'
    ask_html = html.escape(d["ask"], quote=False).replace("{P}", f'<a href="{PARTNERS}" style="color:#0a7d5a;">Partners page</a>')
    parts = ['<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#1d2b3a;max-width:560px;">',
             '<p style="margin:0 0 18px 0;"><img src="cid:att0" width="220" alt="Save One Person" style="display:block;border:0;width:220px;height:auto;"></p>',
             p(html.escape(d["greet"]))]
    parts += [p(html.escape(t, quote=False)) for t in d["intro"]]
    parts.append(f'<p style="margin:0 0 6px 0;"><b>{html.escape(gh)}</b></p>')
    parts.append('<ul style="margin:0 0 14px 0;padding-left:20px;">' + "".join(f"<li>{html.escape(g, quote=False)}</li>" for g in d["gains"]) + "</ul>")
    parts += [p(ask_html), p(html.escape(d["close"], quote=False)), '<p style="margin:0;">Warm regards,</p>', "</div>"]
    h = "\n".join(parts) + "\n" + FOOTER
    # Plain text
    body_txt = "\n\n".join([d["greet"], *d["intro"], gh + ":\n" + "\n".join("- " + g for g in d["gains"]),
                            d["ask"].replace("{P}", f"Partners page ({PARTNERS})"), d["close"], "Warm regards,"])
    txt = body_txt + "\n\n" + PLAIN_FOOTER
    words = len(re.findall(r"\S+", body_txt.replace(f" ({PARTNERS})", "")))
    (HERE / f"{d['key']}.html").write_text(h)
    (HERE / f"{d['key']}.txt").write_text(txt)
    out[d["key"]] = dict(company=c, to=d["to"], subject=d["subject"], words=words)
    print(d["key"], words, d["to"])
(HERE / "index.json").write_text(json.dumps(out, indent=1))
