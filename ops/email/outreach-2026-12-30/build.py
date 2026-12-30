"""Build the Wednesday Dec 30, 2026 podcast guest pitches (HTML + plain text). No money ask.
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
 dict(key="01-speak-up-for-your-health", org="Speak Up For Your Health (Dr. Archelle Georgiou)", short="Speak Up For Your Health",
      to="archelle@archellemd.com", source="https://feeds.megaphone.fm/speak-up-for-your-health",
      greeting="Dear Dr. Georgiou,",
      subject="Speak Up For Your Health guest idea: when speaking up means asking the world for a kidney",
      why=("Your episode with Geralyn Ritter on life after Amtrak 188 and your conversation with Carol Honig "
           "(\"Not One Decision, but Every Decision\") show how much it matters when patients speak up. For people who "
           "need a kidney, speaking up has one more step: asking strangers to consider becoming a living donor. "
           "That's the moment I help families with."),
      angles=["Speaking up, out loud: how patients and families can share their story publicly to find a living donor.",
              "Living donation, plainly explained: who can donate, paired exchange, and why you don't have to be a match to help.",
              "What families go through while they wait, told through 3-year-old William's search for a donor."],
      gains=["A powerful new example of patient self-advocacy, the heart of your show.",
             "A practical, hopeful takeaway: listeners learn exactly how to help someone who needs a donor."],
      william=True),
 dict(key="02-journeys-of-hope", org="Journeys of Hope (Blythedale Children's Hospital)", short="Journeys of Hope",
      to="podcast@blythedale.org", source="https://feeds.transistor.fm/journeys-of-hope",
      greeting="Dear Rebecca and the Journeys of Hope team,",
      subject="Journeys of Hope guest idea: helping a 3-year-old find a living kidney donor",
      why=("Congratulations on a year of Journeys of Hope. Your episode with Susan Murray on how social workers guide "
           "families, and your Holiday Express episode with Tim McLoone, capture what it means to walk beside medically "
           "fragile children and their parents. So much of our work is with families like the ones Blythedale serves."),
      angles=["When your child needs an organ: how families can tell their story to find a living donor.",
              "The power of a community: how TV, radio and strangers come together for one child.",
              "Hope while you wait, told through 3-year-old William's search for a living kidney donor."],
      gains=["A New York story that fits your show: families, children's health and hope.",
             "Practical guidance your families can use, plus a clear way for listeners to help a child right now."],
      william=True),
 dict(key="03-growing-the-gift", org="Growing the Gift (Transplant Families / COTA)", short="Growing the Gift",
      to="melissa@transplantfamilies.org", source="https://podcasts.apple.com/podcast/id1647684762",
      greeting="Dear Melissa,",
      subject="Growing the Gift guest idea: how the media helps children find a living donor",
      why=("Your November episode with donor mom Susan Angel Miller, and your conversation with Jennifer Lau on finding "
           "community in biliary atresia, speak straight to the families Save One Person works with. Many of the "
           "children we help are waiting for the same gift your listeners know so well."),
      angles=["From a TV segment to a match: how the media can help a child find a living donor.",
              "Telling your child's story publicly: what to share, what to keep private, and how to start.",
              "A search happening now: 3-year-old William Fritts, who needs a living kidney donor."],
      gains=["A fresh, practical topic for transplant families: using the media to find a donor.",
             "A clear way for your listeners to help a child who is waiting right now."],
      william=True),
 dict(key="04-major-pain", org="Major Pain podcast (Jesse Mercury)", short="Major Pain",
      to="majorpainpodcast@gmail.com", source="https://podcasts.apple.com/us/podcast/major-pain/id1562947550",
      greeting="Dear Jesse,",
      subject="Major Pain guest idea: living with kidney failure while searching for a donor",
      why=("Your conversation with Mindy Uhrlaub on ALS, advocacy and acceptance, and your episode on Sensory Dimensions "
           "turning chronic pain into art, give people with chronic illness a real voice. Kidney failure is one of the "
           "most exhausting chronic illnesses there is, and for many patients the best way out is a living donor."),
      angles=["Living with kidney failure: what dialysis takes from people, and what a transplant gives back.",
              "Asking for help: how patients find the courage to ask strangers for a kidney, and how the media helps.",
              "How listeners can help, even if they never donate: sharing one story can change a life."],
      gains=["A chronic-illness story your listeners rarely hear, told with honesty and hope.",
             "Real advocacy tools for listeners: how to tell your story and ask for what you need."],
      william=False),
 dict(key="05-into-the-supernatural", org="Into the Supernatural (Jen Lilley & Billy Hallowell)", short="Into the Supernatural",
      to="edifiplayingwithfire@gmail.com", source="https://feeds.transistor.fm/into-the-supernatural",
      greeting="Dear Jen and Billy,",
      subject="Into the Supernatural guest idea: \"How to Create a Miracle\" and the strangers who save lives",
      why=("Your show opens with a question I've spent years living: do miracles still happen today? Your episodes with "
           "Bruce Van Natta (\"I Heard My Heart Stop\") and Dr. Michael Guillen are exactly the kind of stories that "
           "move people. I see miracles in my work whenever a stranger decides to give someone a kidney."),
      angles=["Miracles still happen: true stories of strangers who became living organ donors.",
              "Is there a God? What I've learned from my books \"Is There a God?\" and \"How to Create a Miracle\".",
              "How ordinary people can be part of someone's miracle this year."],
      gains=["True, hopeful miracle stories that fit your show and your audience.",
             "A way for listeners to act on their faith: helping someone who needs a life-saving donor."],
      william=False),
 dict(key="06-real-life-angel-encounters", org="Real Life Angel Encounters (Christi Clemons Hoffman)", short="Real Life Angel Encounters",
      to="angelencounterspodcast@gmail.com", source="https://feeds.megaphone.fm/reallifeangelencounters",
      greeting="Dear Christi,",
      subject="Real Life Angel Encounters guest idea: earth angels who give the gift of life",
      why=("Your recent episodes \"When Heaven Speaks\" with Stephen Chong and \"Saved by Invisible Hands\" remind "
           "listeners that help often comes when we least expect it. In my work, I meet earth angels all the time: "
           "strangers who hear about someone in need and step forward to become living organ donors."),
      angles=["Earth angels: true stories of strangers who saved a life by becoming living donors.",
              "Signs, faith and miracles behind my books \"Is There a God?\" and \"How to Create a Miracle\".",
              "How listeners can become someone's answered prayer."],
      gains=["Moving, true stories of everyday angels, right in your show's lane.",
             "A hopeful message listeners can act on in real life."],
      william=False),
 dict(key="07-conspiracy-of-goodness", org="Conspiracy of Goodness (Goodness Exchange)", short="Conspiracy of Goodness",
      to="hellothere@goodness-exchange.com", source="https://anchor.fm/s/d97558bc/podcast/rss",
      greeting="Dear Dr. Ulrich and the Goodness Exchange team,",
      subject="Conspiracy of Goodness guest idea: strangers who give a kidney, and the media that helps them",
      why=("\"No end to the evidence that a bright future is possible\" is exactly what I see in my work. Your episodes "
           "with Srikumar Rao and with Kat Close and Marie Brodsky of WISE Connect show how much good happens when people "
           "connect. Save One Person connects people in a very direct way: a stranger hears a story and saves a life."),
      angles=["The best news you'll hear this year: strangers who became living kidney donors.",
              "Using the news for good: how TV and radio stories help people find a life-saving donor.",
              "How one person can start a ripple of goodness, and how I built Save One Person."],
      gains=["Real, documented good-news stories, the heart of your show.",
             "An uplifting action for listeners who want to do something good right away."],
      william=False),
 dict(key="08-fearless-fabulous-you", org="Fearless Fabulous You! (Melanie Young)", short="Fearless Fabulous You!",
      to="melanie@melanieyoung.com", source="https://melanieyoung.com/contact-us/",
      greeting="Dear Melanie,",
      subject="Fearless Fabulous You! guest idea: a woman founder using the media to save lives",
      why=("Your show celebrates women social-impact entrepreneurs, like Cancer Culture founders Beth Love and Rachel "
           "Burns, and women living life on their own terms. That's my story: I started Save One Person in New York, "
           "now lead it from Miami, and use TV and radio to help people find living organ donors."),
      angles=["A fearless second act: how I turned media know-how into a life-saving nonprofit.",
              "Getting your cause on TV: what I've learned pitching PIX11, NY1, FOX 5 and 1010 WINS.",
              "Faith, grit and miracles, from my books \"Is There a God?\" and \"How to Create a Miracle\"."],
      gains=["A woman social-impact founder with real media results behind her story.",
             "Practical takeaways for your listeners: telling a story that moves people to act."],
      william=False),
 dict(key="09-grit-grace-inspiration", org="Grit, Grace, & Inspiration (Kevin Lowe)", short="Grit, Grace, & Inspiration",
      to="Podcast@GritGraceInspiration.com", source="https://podcasts.apple.com/podcast/id1511704034",
      greeting="Dear Kevin,",
      subject="Grit, Grace, & Inspiration guest idea: finding hope when you need a medical miracle",
      why=("Your episode \"Finding Hope When Life Doesn't Turn Out The Way You Prayed\" and your conversation with "
           "Jermaine Ee of HeirLight speak to something I see every day. The people I help are waiting for a medical "
           "miracle, and you know firsthand what it means to rebuild a life after surgery changes everything."),
      angles=["Grit and grace while you wait: how patients keep hope alive while searching for a donor.",
              "When strangers become miracles: everyday people who chose to become living donors.",
              "Building something that matters after life changes course, and how I started Save One Person."],
      gains=["A story of resilience and faith that fits your show and your own journey.",
             "A hopeful, concrete way for listeners to turn inspiration into action."],
      william=False),
 dict(key="10-bravehearted-woman", org="The BraveHearted Woman (Dawn Damon)", short="The BraveHearted Woman",
      to="dawn@dawnscottdamon.com", source="https://podcasts.apple.com/us/podcast/id1568146496",
      greeting="Dear Dawn,",
      subject="A braveheart story for your show: a woman founder who uses the media to save lives",
      why=("You invite listeners to send their braveheart stories, and your recent episodes with Joanna Horton McPherson "
           "on reclaiming your voice and Dr. Elsa John on freedom after trauma are about women who chose courage. "
           "Mine is about reinvention with a purpose: building a nonprofit that helps people find living organ donors."),
      angles=["Bold reinvention: how I turned media know-how into a life-saving mission.",
              "Faith and miracles, from my books \"Is There a God?\" and \"How to Create a Miracle\".",
              "Using your voice for someone else: how sharing one story can save a life."],
      gains=["A braveheart story of midlife purpose, faith and courage, right in your show's lane.",
             "An inspiring action your listeners can take for someone in need."],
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
logo = os.path.normpath(os.path.join(OUT, "..", "save-one-person-logo-300.jpg"))
json.dump(dict(logo=f"sha256:{hashlib.sha256(open(logo,'rb').read()).hexdigest()}:{logo}", letters=manifest),
          open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
print(len(manifest), "letters")
