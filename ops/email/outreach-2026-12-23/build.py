"""Build the Wednesday Dec 23, 2026 podcast guest pitches (HTML + plain text). No money ask.
William's donor page linked as a donor-awareness angle only."""
import html, json, os, hashlib
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.saveonepersonnow.org"
WILLIAM = "https://www.saveonepersonnow.org/urgent-requests/help-william-find-a-living-kidney-donor"
TONY = "https://www.saveonepersonnow.org/media/tony-robbins-podcast-features-founder-of-save-one-person-the-gift-of-g"

INTRO = ("I'm Lauren Finkelstein, founder of Save One Person, a 501(c)(3) nonprofit that uses the media to help people "
         "find a living organ donor or a medical miracle. We started in New York (I'm now based in Miami), our Save One "
         "Alerts have been covered by PIX11, NY1, FOX 5 and 1010 WINS, and I was a guest on the Tony Robbins Podcast.")
WILLIAM_P = ("Right now we're helping William Fritts, a 3-year-old who needs a living kidney donor; SNL and Nickelodeon "
             "star Madisyn Shipman is supporting his search.")
GAINS_COMMON = [
    "A guest with real on-air experience (TV, radio and the Tony Robbins Podcast) who keeps the conversation moving.",
    "We'd share your episode with our community on Save One Person's Instagram, Facebook and TikTok and in our weekly Save One Alert email.",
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
 dict(key="01-podcastdx", org="PodcastDX", short="PodcastDX", to="info@PodcastDX.com",
      source="https://podcasts.apple.com/us/podcast/podcastdx/id1366667008",
      greeting="Dear Lita, Jean Marie and Ron,",
      subject="Guest idea for PodcastDX: the kidney shortage, and how a TV story finds a living donor",
      why=("PodcastDX gives listeners the real story behind a diagnosis, from Breast Implant Illness to this month's "
           "Depression Buster episode for the holidays. One topic I'd love to bring you is kidney failure, and the "
           "simple fact that most people don't know they can save a life as a living donor."),
      angles=["How the media finds living kidney donors: the Save One Alert, from a TV segment to a match.",
              "Living donation, plainly explained: who can donate, paired exchange, and why you don't have to be a match to help.",
              "What families go through while they wait, told through William's search for a donor."],
      gains=["A fresh health topic your listeners rarely hear about, with a hopeful, practical takeaway.",
             "Real patient stories that make the medicine human, the heart of what PodcastDX does."],
      william=True),
 dict(key="02-everyday-warriors", org="Everyday Warriors Podcast", short="Everyday Warriors",
      to="everydaywarriorspodcast@gmail.com", source="https://podcasts.apple.com/podcast/id1738846986",
      greeting="Dear Trudie,",
      subject="Everyday Warriors guest idea: the everyday people who save a stranger's life",
      why=("Your conversations with people like Victoria Allen and Traci Kasper (\"Don't Give up, Get Up!\") show "
           "listeners what resilience looks like up close. The people I work with are everyday warriors too: patients "
           "fighting to stay alive while they search for a donor, and strangers who step up to give a kidney."),
      angles=["Strangers who said yes: everyday people who became living donors after seeing a story on TV.",
              "Never giving up: how families keep hope alive while they search for a donor.",
              "How one person can start something that saves lives, and how I built Save One Person."],
      gains=["An uplifting, true story of ordinary people doing something extraordinary, right in your show's lane.",
             "A clear, hopeful action for listeners who finish the episode wanting to help someone."],
      william=True),
 dict(key="03-unstoppable-mindset", org="Unstoppable Mindset", short="Unstoppable Mindset",
      to="speaker@michaelhingson.com", source="https://michaelhingson.com/category/uncategorized/page/2/",
      greeting="Dear Mr. Hingson,",
      subject="Unstoppable Mindset guest idea: using the media to save one person at a time",
      why=("Congratulations on 500 episodes of Unstoppable Mindset. Your guests, from caregivers turned patient "
           "advocates to people turning setbacks into blessings, show what an unstoppable purpose looks like. "
           "I'd love to share mine: using TV and radio to find living organ donors for people who have run out of time."),
      angles=["An unstoppable mission: how one idea became Save One Alerts on PIX11, NY1, FOX 5 and 1010 WINS.",
              "Faith, miracles and not taking no for an answer, from my books \"Is There a God?\" and \"How to Create a Miracle\".",
              "How any listener can be part of a life-saving story, even if they never donate an organ."],
      gains=["A guest whose story fits your show's theme of purpose over obstacles.",
             "A message of hope and action your audience can use right away."],
      william=False),
 dict(key="04-wickedly-smart-women", org="Wickedly Smart Women", short="Wickedly Smart Women",
      to="listeners@wickedlysmartwomen.com", source="https://podcasts.apple.com/ca/podcast/wickedly-smart-women/id1479603286",
      greeting="Dear Anjel,",
      subject="Wickedly Smart Women guest idea: building a nonprofit that uses the media to save lives",
      why=("Your episodes with women who found a new calling, like Carol Lin leaving CNN, are about using your skills "
           "for something that matters. That's my story too: I built Save One Person to use the power of TV and "
           "radio to find living organ donors for people who need a miracle."),
      angles=["A new calling: how I turned media know-how into a life-saving nonprofit.",
              "Getting on TV for a cause: what I've learned pitching PIX11, NY1, FOX 5 and 1010 WINS.",
              "Leading with heart: building a mission-driven organization as a woman founder."],
      gains=["A woman founder's story with real results and real media proof behind it.",
             "Practical takeaways your listeners can use: pitching the media, telling a story that moves people to act."],
      william=False),
]

e = html.escape
manifest = []
for L in LETTERS:
    s = L["short"]
    gains = L["gains"] + GAINS_COMMON
    ask = f"I'd love to be a guest on {s}. Here are a few episode ideas:"
    w_html = f'<p {P}>{e(WILLIAM_P)} His story: <a href="{WILLIAM}" {A}>saveonepersonnow.org/urgent-requests/help-william-find-a-living-kidney-donor</a></p>' if L["william"] else ""
    w_txt = f"\n{WILLIAM_P} His story: {WILLIAM}\n" if L["william"] else ""
    li = lambda xs: "".join(f'<li style="margin-bottom:6px">{e(x)}</li>' for x in xs)
    body_html = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">
<p style="margin:0 0 16px 0"><img src="cid:att0" width="220" alt="Save One Person"></p>
<p {P}>{e(L['greeting'])}</p>
<p {P}>{e(L['why'])}</p>
<p {P}>{e(INTRO)} You can hear that interview here: <a href="{TONY}" {A}>The Tony Robbins Podcast, &quot;The Gift of Gratitude&quot;</a>.</p>
{w_html}<p style="margin:18px 0 6px 0;font-weight:bold;color:#0f2a4a">What {e(s)} gains</p>
<ul style="margin:0 0 14px 18px;padding:0">{li(gains)}</ul>
<p {P}>{e(ask)}</p>
<ul style="margin:0 0 14px 18px;padding:0">{li(L['angles'])}</ul>
<p {P}>You can see our work at <a href="{SITE}" {A}>saveonepersonnow.org</a>. If it helps, I'm happy to hop on a 15-minute call to talk it through, and I can record whenever works for you.</p>
<p {P}>And if this isn&#39;t a fit, just reply &quot;no thanks&quot; and you won&#39;t hear from us again.</p>
<p style="margin:0">Warmly,<br>Lauren</p>
{FOOTER_HTML}</div>"""
    t = lambda xs: "\n".join(f"- {x}" for x in xs)
    body_txt = f"""{L['greeting']}

{L['why']}

{INTRO} You can hear that interview here: {TONY}
{w_txt}
What {s} gains
{t(gains)}

{ask}
{t(L['angles'])}

You can see our work at {SITE}. If it helps, I'm happy to hop on a 15-minute call to talk it through, and I can record whenever works for you.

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
