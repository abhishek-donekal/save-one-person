"""Build the Dec 31, 2026 Thursday sponsor letters (HTML + plain text) for Lauren's OK."""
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

STD = "Our alerts have aired on FOX 5, PIX11, NY1 and 1010 WINS."
L = [
 dict(key="mgb", company="Mass General Brigham", to="mridings@mgb.org",
  subject="Mass General Brigham and Save One Person: more living kidney donors in 2027",
  greet="Dear McKenzie Ridings,",
  intro=["Mass General Brigham performs more living-donor kidney transplants than any other center in New England, and your research on fairer access to transplants shows real care for who gets that chance.",
         "Save One Person, a 501(c)(3) started in New York and now based in Miami, helps people find living kidney donors by telling their stories on TV, radio and social media. " + STD],
  gains=["Your name on stories that move people to become living donors",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Ready-made content for your teams, plus a year-end impact report"],
  ask="I would like to invite Mass General Brigham to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by Mass General Brigham\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and thank-yous across our channels.",
  close="Could you pass this along, or join a short call in January?"),
 dict(key="metroplus", company="MetroPlusHealth", to="domingmi@metroplus.org",
  subject="MetroPlusHealth and Save One Person: a 2027 partnership for New Yorkers",
  greet="Dear Ms. Dominguez,",
  intro=["MetroPlusHealth serves nearly 700,000 New Yorkers, and your 17 days with NYC FC at the World Cup Fan Zone in Queens showed how well you meet people where they are.",
         "Save One Person was born in New York. We are a 501(c)(3), now based in Miami, that helps people find living kidney donors by sharing their stories on TV, radio and social media. " + STD],
  gains=["MetroPlusHealth's name on hopeful New York stories people share",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content for your members and staff, and a year-end impact report"],
  ask="I am inviting MetroPlusHealth to be our $25,000 Presenting Sponsor for 2027. That includes your logo on our {P} and homepage for 12 months, \"Presented by MetroPlusHealth\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and a thank-you across our channels.",
  close="Would you share this with your community partnerships team, or join a short call?"),
 dict(key="virtua", company="Virtua Health", to="MediaRelations@virtua.org",
  subject="Virtua Health and Save One Person: shortening the wait for South Jersey",
  greet="Dear Mr. Moise,",
  intro=["Virtua is South Jersey's only center for organ transplantation, and your own site notes that the wait for a kidney is usually more than four years. A living donor can shorten it.",
         "Finding that donor is what Save One Person does. We are a 501(c)(3), started in New York and now based in Miami, that shares patients' stories on TV, radio and social media. " + STD],
  gains=["Virtua's name on stories that inspire people across the region to donate",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Ready-made content for your teams and a year-end impact report"],
  ask="I would like to invite Virtua Health to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by Virtua Health\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and thank-yous across our channels.",
  close="Could you pass this to the right leader, or join me for a short call?"),
 dict(key="urmc", company="UR Medicine", to="leslie_white@urmc.rochester.edu",
  subject="UR Medicine and Save One Person: honoring living donors in 2027",
  greet="Dear Ms. White,",
  intro=["Your April story about Strong's transplant teams honoring donors stayed with me: 237 transplants in 2025, 64 patients helped by living donors, and about 500 people still waiting.",
         "Save One Person, a 501(c)(3) started in New York and now based in Miami, helps those who are waiting find a living kidney donor by telling their stories on TV, radio and social media. " + STD],
  gains=["UR Medicine's name on stories that turn neighbors into living donors",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Content your teams can share, and a year-end impact report"],
  ask="I would like to invite UR Medicine to be our $25,000 Presenting Sponsor for 2027. That includes your logo on our {P} and homepage for a year, \"Presented by UR Medicine\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and thank-yous across our channels.",
  close="Would you kindly pass this to the colleague who handles partnerships, or join a short call?"),
 dict(key="sandoz", company="Sandoz", to="Media.Info@sandoz.com",
  subject="Sandoz and Save One Person: a 2027 partnership for kidney patients",
  greet="Dear Sandoz US Media Relations team,",
  intro=["Your launch of an affordable iron sucrose injection for people with chronic kidney disease noted that CKD puts nearly 19 million Americans at high risk for anemia. Some will one day need a kidney.",
         "Save One Person, a 501(c)(3) based in Miami, helps those patients find living donors by sharing their stories on TV, radio and social media. " + STD],
  gains=["Sandoz's name next to hopeful stories from the kidney community you serve",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content and a year-end impact report (sponsors never choose patients or appear in medical content)"],
  ask="I am inviting Sandoz to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for 12 months, \"Presented by Sandoz\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and a thank-you across our channels.",
  close="Could you forward this to your corporate giving colleagues, or join a short call?"),
 dict(key="bd", company="BD", to="Megan.Dubrowski@bd.com",
  subject="BD and Save One Person: from dialysis access to a living donor",
  greet="Dear Ms. Dubrowski,",
  intro=["BD's Pristine hemodialysis catheter is part of daily life for many people on dialysis. Many of them are also hoping for a living kidney donor, and that is where Save One Person comes in.",
         "We are a 501(c)(3), started in New York and now based in Miami, that shares patients' stories on TV, radio and social media so the right stranger can step forward. " + STD],
  gains=["BD's name beside stories of people getting a second chance",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content your employees will be proud to share, and an impact report"],
  ask="I would like to invite BD to be our $25,000 Presenting Sponsor for 2027. That includes your logo on our {P} and homepage for a year, \"Presented by BD\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and thank-yous across our channels.",
  close="Could you share this with your corporate giving team, or join a short call?"),
 dict(key="ascensia", company="Ascensia Diabetes Care", to="lorraine.chandler@ascensia.com",
  subject="Ascensia and Save One Person: the moment everything changed",
  greet="Dear Ms. Chandler,",
  intro=["Your World Diabetes Day competition, \"This Is the Moment Everything Changed,\" captures something we see every week. Diabetes is a leading cause of kidney failure, and for our patients the moment everything changes is when a living donor says yes.",
         "Save One Person, a 501(c)(3) based in Miami, helps make that moment happen by sharing patients' stories on TV, radio and social media. " + STD],
  gains=["Ascensia's name on real stories of hope that people share",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content for your community, plus a year-end impact report"],
  ask="I am inviting Ascensia to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by Ascensia\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and thank-yous across our channels.",
  close="Would you join me for a short call, or point me to the right colleague?"),
 dict(key="blackstone", company="Blackstone", to="christine.anderson@blackstone.com",
  subject="Blackstone in New York and Miami: a 2027 partnership with Save One Person",
  greet="Dear Ms. Anderson,",
  intro=["Blackstone is New York based and is building its new technology hub in downtown Miami, with 215 new jobs. Those are our two cities too: Save One Person started in New York and is now based in Miami.",
         "We are a 501(c)(3) that helps people find living kidney donors by telling their stories on TV, radio and social media. " + STD],
  gains=["Blackstone's name on life-saving stories in both of your home cities",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "A meaningful way to welcome your new Miami team, plus a year-end impact report"],
  ask="I would like to invite Blackstone to be our $25,000 Presenting Sponsor for 2027. That includes your logo on our {P} and homepage for a year, \"Presented by Blackstone\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and thank-yous across our channels.",
  close="Could you pass this to the right colleague in corporate affairs, or join a short call?"),
 dict(key="kaplan", company="Kaplan", to="russell.schaffer@kaplan.com",
  subject="Kaplan and Save One Person: two South Florida organizations, one 2027 partnership",
  greet="Dear Mr. Schaffer,",
  intro=["Congratulations on opening Ohana Preparatory School in Dania Beach. \"Kaplan is proud to call South Florida home\" is a line we feel too.",
         "Save One Person is a Miami-based 501(c)(3) that helps people find living kidney donors by sharing their stories on TV, radio and social media. Our stories also teach families how living donation works. " + STD],
  gains=["Kaplan's name on hopeful stories South Floridians share",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content for your employees and students, and a year-end impact report"],
  ask="I am inviting Kaplan to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for 12 months, \"Presented by Kaplan\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a campaign named for you, and a thank-you across our channels.",
  close="Would you share this with your community relations colleagues, or join me for a short call?"),
 dict(key="fontainebleau", company="Fontainebleau Miami Beach", to="pr@fontainebleau.com",
  subject="Fontainebleau Miami Beach and Save One Person: a 2027 partnership",
  greet="Dear Fontainebleau public relations team,",
  intro=["Fontainebleau is one of Miami Beach's great landmarks and employers, and your new pool deck expansion will bring hundreds more jobs to our community.",
         "Save One Person is a Miami-based 501(c)(3), started in New York, that helps people find living kidney donors by sharing their stories on TV, radio and social media. " + STD],
  gains=["Fontainebleau's name on life-saving stories from your own community",
         "A mention in our press releases and pitches to about 16,000 media contacts",
         "Co-branded content your team and guests will love, plus a year-end impact report"],
  ask="I would like to invite Fontainebleau Miami Beach to be our $25,000 Presenting Sponsor for 2027: your logo on our {P} and homepage for a year, \"Presented by Fontainebleau\" on our Person of the Week videos and posts, your logo in our weekly Save One Alert email, a named campaign, and thank-yous across our channels.",
  close="Could you pass this to the right person for community partnerships, or join a short call?"),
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
