"""Fri Jan 1, 2027 major-philanthropist partner invitations. No dollar amounts quoted, no patient links (money-adjacent ask)."""
import html, json, os, hashlib, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outreach-2026-12-31"))
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.saveonepersonnow.org"
A = 'style="color:#0a7d5a"'; P = 'style="margin:0 0 14px 0"'
src = open(os.path.join(OUT, "..", "outreach-2026-12-31", "build.py")).read()
FOOTER_HTML = re.search(r'FOOTER_HTML = f"""(.*?)"""', src, re.S).group(1).replace("{SITE}", SITE).replace("{A}", A)
FOOTER_TEXT = re.search(r'FOOTER_TEXT = """(.*?)"""', src, re.S).group(1)
INTRO = ("I'm Lauren Finkelstein, founder of Save One Person, a 501(c)(3) nonprofit that uses the media to help people "
         "find a living organ donor or a medical miracle. We started in New York (I'm now based in Miami), and our "
         "Save One Alerts have aired on PIX11, NY1, FOX 5 and 1010 WINS; I've also been a guest on the Tony Robbins Podcast.")
L = [
 dict(key="01-righteous-persons", org="Righteous Persons Foundation (Steven Spielberg & Kate Capshaw)", short="the Righteous Persons Foundation", gt="What the Righteous Persons Foundation gains",
      to="grants@righteouspersons.org", source="https://www.righteouspersons.org/letters-of-inquiry/",
      greeting="Dear Righteous Persons Foundation team,",
      subject="Before your February LOI deadline: storytelling that helps strangers save a life",
      why=["The Righteous Persons Foundation believes in the power of art and storytelling to move people to act. That is exactly how Save One Person works: we tell one person's story well, on the air and online, so that a stranger who has never met them steps forward to become their living donor.",
           "Your name and ours share the same simple idea: saving one life matters."],
      ask=("I'd like to invite the Foundation to partner with Save One Person. Before your February 17 deadline, may I send a "
           "short Letter of Inquiry for a national storytelling project that helps more patients find living donors? "
           "I'd also welcome a 15-minute call first, if that would help us shape it to your guidelines."),
      gains=["Storytelling with a measurable, life-saving result: each story has a clear goal, a donor coming forward.",
             "National reach from a media-proven team: our stories have aired on PIX11, NY1, FOX 5 and 1010 WINS.",
             "Your values, seen in action: strangers choosing to give the gift of life, told in a way people share.",
             "Recognition if you want it: the Foundation named on our Partners page, in our weekly Save One Alert email and in a year-end impact report, or a quiet gift if you prefer."]),
 dict(key="02-rays-up", org="Tampa Bay Rays / Rays Up Foundation", short="the Rays", gt="What the Rays gain",
      to="community@raysbaseball.com", source="https://www.mlb.com/rays/community/grant-program",
      greeting="Dear Rays Community team,",
      subject="A 2027 idea for the Rays: helping Floridians find living kidney donors",
      why=["The Rays already show up for health in Tampa Bay: years of free dental care for kids through Team Smile, and player visits with patients at Orlando Health Bayfront Hospital. Save One Person adds a new way for a team to help: using its voice so a neighbor who needs a kidney can find a living donor."],
      ask=("I'd like to invite the Rays to partner with and sponsor Save One Person in 2027, for example as the team behind "
           "living-donor awareness for Florida. Could we set up a 15-minute call in January to talk about what that could look like?"),
      gains=["The Rays' name next to life-saving stories Floridians share: a fan hears a story and becomes someone's donor.",
             "Goodwill and earned media: we'd name the Rays in our press outreach to TV, radio and news outlets.",
             "Ready-made co-branded content for your channels and players, with no extra work for your staff.",
             "Recognition on our Partners page, our Instagram, Facebook and TikTok, our weekly Save One Alert email and a year-end impact report."]),
]
man = {"letters": []}
logo = "/home/claude/save-one-person/ops/email/save-one-person-logo-300.jpg"
man["logo"] = f"sha256:{hashlib.sha256(open(logo,'rb').read()).hexdigest()}:{logo}"
e = html.escape
for d in L:
    gains_title = d["gt"]
    h = ['<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#222;max-width:600px">',
         '<p style="margin:0 0 16px 0"><img src="cid:att0" width="220" alt="Save One Person"></p>',
         f'<p {P}>{e(d["greeting"])}</p>']
    h += [f'<p {P}>{e(w)}</p>' for w in d["why"]]
    h.append(f'<p {P}>{e(INTRO)}</p>')
    h.append(f'<p style="margin:18px 0 6px 0;font-weight:bold;color:#0f2a4a">{e(gains_title)}</p>')
    h.append('<ul style="margin:0 0 14px 18px;padding:0">' + "".join(f'<li style="margin-bottom:6px">{e(g)}</li>' for g in d["gains"]) + '</ul>')
    h.append(f'<p {P}><b>{e(d["ask"])}</b></p>')
    h.append(f'<p {P}>You can see our work at <a href="{SITE}" {A}>saveonepersonnow.org</a>.</p>')
    h.append(f'<p {P}>And if this isn&#39;t a fit, just reply &quot;no thanks&quot; and you won&#39;t hear from us again.</p>')
    h.append('<p style="margin:0">Warm regards, and happy New Year,<br>Lauren</p>')
    h.append(FOOTER_HTML + '</div>')
    t = [d["greeting"], ""] + sum([[w, ""] for w in d["why"]], []) + [INTRO, "", gains_title] + [f"- {g}" for g in d["gains"]] + ["", d["ask"], "", f"You can see our work at {SITE}", "", 'And if this isn\'t a fit, just reply "no thanks" and you won\'t hear from us again.', "", "Warm regards, and happy New Year,", "Lauren", "", FOOTER_TEXT]
    for ext, body in (("html", "\n".join(h)), ("txt", "\n".join(t))):
        p = os.path.join(OUT, f"{d['key']}.{ext}"); open(p, "w").write(body)
        d[ext] = f"sha256:{hashlib.sha256(body.encode()).hexdigest()}:{p}"
    man["letters"].append({k: d[k] for k in ("key","org","to","subject","source","html","txt")})
json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
print(json.dumps(man, indent=1))
