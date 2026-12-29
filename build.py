#!/usr/bin/env python3
"""Build the badge showcase from badges.json. Standard library only."""
import json, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ROOT, "badges.json")))
E = html.escape
INK = "#1a1a1a"

def out(path, text):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(text)

def icon(kind, x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
    body = {
      "submitted": '<path d="M8 3h14l6 6v20H8z"/><path d="M22 3v6h6"/><path d="M12 19l4 4 8-9"/>',
      "in progress": '<circle cx="18" cy="17" r="13"/><path d="M18 17V9"/><path d="M18 17l6 3"/>',
      "upcoming": '<rect x="5" y="7" width="26" height="23" rx="2"/><path d="M5 14h26"/><path d="M12 3v7M24 3v7"/>',
      "practice": '<path d="M18 3l13 5v9c0 8-6 13-13 15C11 30 5 25 5 17V8z"/><path d="M12 17l4 4 8-9"/>',
      "record": '<ellipse cx="18" cy="8" rx="12" ry="4.5"/><path d="M6 8v17c0 2.5 5.4 4.5 12 4.5s12-2 12-4.5V8"/><path d="M6 16.5c0 2.5 5.4 4.5 12 4.5s12-2 12-4.5"/>',
      "identity": '<circle cx="18" cy="12" r="6.5"/><path d="M6 31c1.5-7 6-10 12-10s10.5 3 12 10"/>',
    }[kind]
    return g + body + "</g>"

def wrap(text, n):
    words = []
    for w in text.split():
        while len(w) >= n and "-" in w[1:-1]:
            i = w.index("-", 1) + 1
            words.append(w[:i]); w = w[i:]
        words.append(w)
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= n: cur = (cur + " " + w).strip()
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

STATUS_FILL = {"submitted": "#d9f2e3", "in progress": "#fff1c2", "upcoming": "#dcecff"}
BASIS_FILL = {"Public record": "#dcecff", "Automated check": "#e6f4ea", "Self-attested": "#fff1c2", "Self-described": "#f3e8ff"}
FONT = 'font-family="Verdana, DejaVu Sans, sans-serif"'

def contest_svg(c):
    W, H = 360, 214
    title = wrap(c["contest"], 23)[:4]
    entry = wrap(c["entry"], 44)[:2]
    t = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         f'<title id="t">{E(c["contest"])}: {E(c["status"])}</title>',
         f'<desc id="d">Contest entry badge. Entry: {E(c["entry"])}. Status: {E(c["status"])}. {E(c["date_label"])} {E(c["date_text"])}. {E(c["deadline"])}.</desc>',
         f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="3"/>',
         icon(c["status"], 16, 16, 1.25)]
    y = 34
    for ln in title:
        t.append(f'<text x="74" y="{y}" {FONT} font-size="17" font-weight="bold" fill="{INK}">{E(ln)}</text>'); y += 22
    y = max(y + 6, 88)
    if len(title) >= 4: y = 116
    for ln in entry:
        t.append(f'<text x="18" y="{y}" {FONT} font-size="13" fill="#222222">{E(ln)}</text>'); y += 17
    t.append(f'<rect x="18" y="148" width="150" height="30" rx="15" fill="{STATUS_FILL[c["status"]]}" stroke="{INK}" stroke-width="2.5"/>')
    cx, cy = 36, 163
    if c["status"] == "submitted":
        t.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')
    elif c["status"] == "in progress":
        t.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/><path d="M{cx} {cy-7} A7 7 0 0 1 {cx} {cy+7} Z" fill="{INK}"/>')
    else:
        t.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>')
    t.append(f'<text x="52" y="168" {FONT} font-size="14" font-weight="bold" fill="{INK}">{E(c["status"].capitalize())}</text>')
    t.append(f'<text x="18" y="200" {FONT} font-size="12.5" fill="#222222">{E(c["date_label"])}: {E(c["date_text"])}</text>')
    t.append("</svg>")
    return "\n".join(t)

def trust_svg(b):
    W, H = 360, 170
    name = wrap(b["name"], 23)[:3]
    dash = ' stroke-dasharray="9 5"' if b["basis"] in ("Self-attested", "Self-described") else ""
    t = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         f'<title id="t">{E(b["name"])}: {E(b["basis"])}</title>',
         f'<desc id="d">{E(b["basis"])} badge. {E(b["criterion"])} Scope: {E(b["scope"])}.</desc>',
         f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="3"{dash}/>',
         icon(b["group"], 16, 16, 1.25)]
    y = 36 if len(name) > 1 else 46
    for ln in name:
        t.append(f'<text x="74" y="{y}" {FONT} font-size="17" font-weight="bold" fill="{INK}">{E(ln)}</text>'); y += 22
    t.append(f'<text x="18" y="104" {FONT} font-size="14" fill="#222222">{E(b["short"])}</text>')
    label = b["basis"]
    pw = int(8.6 * len(label) + 26)
    t.append(f'<rect x="18" y="120" width="{pw}" height="30" rx="6" fill="{BASIS_FILL[label]}" stroke="{INK}" stroke-width="2.5"/>')
    t.append(f'<text x="31" y="140" {FONT} font-size="14" font-weight="bold" fill="{INK}">{E(label)}</text>')
    t.append("</svg>")
    return "\n".join(t)

def shield_svg(label, message, fill):
    cw = 7.2
    lw = int(len(label) * cw + 12); mw = int(len(message) * cw + 12)
    W = lw + mw
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="22" viewBox="0 0 {W} 22" role="img" aria-label="{E(label)}: {E(message)}">
<title>{E(label)}: {E(message)}</title>
<rect x="0.75" y="0.75" width="{W-1.5}" height="20.5" rx="3" fill="#f6f6f6" stroke="{INK}" stroke-width="1.5"/>
<path d="M{lw} 1.5v19" stroke="{INK}" stroke-width="1.5"/>
<rect x="{lw+1}" y="1.5" width="{mw-2.5}" height="19" fill="{fill}"/>
<g {FONT} font-size="11.5" fill="{INK}" text-anchor="middle">
<text x="{lw/2}" y="15">{E(label)}</text>
<text x="{lw + mw/2}" y="15" font-weight="bold">{E(message)}</text>
</g>
</svg>'''

def shields_url(label, message, color):
    q = lambda s: s.replace("-", "--").replace("_", "__").replace(" ", "_")
    return f"https://img.shields.io/badge/{q(label)}-{q(message)}-{color}?style=flat&labelColor=f6f6f6"

RAW = "https://raw.githubusercontent.com/midnghtsapphire/badges/main/"
BLOB = "https://github.com/midnghtsapphire/badges/blob/main/"

snips = ["# Embeddable badge snippets", "", "Each badge has a shields-style SVG in ~~badges/shields/~~. Paste a snippet into a README. Each snippet links to the entry or the evidence.", ""]
for c in D["contests"]:
    out(f'badges/contest/{c["id"]}.svg', contest_svg(c))
    msg = f'{c["status"]}, {c["date_text"]}'
    out(f'badges/shields/contest-{c["id"]}.svg', shield_svg(c["contest"], msg, STATUS_FILL[c["status"]]))
    color = STATUS_FILL[c["status"]].lstrip("#")
    snips += [f'## {c["contest"]}', "", "Local SVG:", "",
              f'[![{c["contest"]}: {msg}]({RAW}badges/shields/contest-{c["id"]}.svg)]({c["link"]})', "",
              "shields.io:", "", f'[![{c["contest"]}: {msg}]({shields_url(c["contest"], msg, color)})]({c["link"]})', ""]
for b in D["trust"]:
    out(f'badges/trust/{b["id"]}.svg', trust_svg(b))
    out(f'badges/shields/trust-{b["id"]}.svg', shield_svg(b["name"], b["basis"].lower(), BASIS_FILL[b["basis"]]))
    color = BASIS_FILL[b["basis"]].lstrip("#")
    ev = b["evidence"][0][1] if b["evidence"] else "https://github.com/midnghtsapphire/badges"
    if not ev.startswith("http"): ev = BLOB + ev
    snips += [f'## {b["name"]}', "", "Local SVG:", "",
              f'[![{b["name"]}: {b["basis"].lower()}]({RAW}badges/shields/trust-{b["id"]}.svg)]({ev})', "",
              "shields.io:", "", f'[![{b["name"]}: {b["basis"].lower()}]({shields_url(b["name"], b["basis"].lower(), color)})]({ev})', ""]
    stub = {
      "@context": ["https://www.w3.org/ns/credentials/v2", "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"],
      "id": f'{BLOB}badges/openbadges/{b["id"]}.json',
      "type": ["VerifiableCredential", "OpenBadgeCredential"],
      "name": b["name"],
      "issuer": {"id": "https://github.com/midnghtsapphire", "type": ["Profile"], "name": "Freedom Angel Corp (self-issued)"},
      "validFrom": b["checked"] + "T00:00:00-07:00",
      "credentialSubject": {
        "type": ["AchievementSubject"],
        "achievement": {"id": f'https://github.com/midnghtsapphire/badges#{b["id"]}', "type": ["Achievement"], "name": b["name"],
                        "description": b["criterion"], "criteria": {"narrative": b["criterion"] + " Scope: " + b["scope"] + ". Limits: " + b["limits"]}}
      },
      "evidence": [{"id": (u if u.startswith("http") else BLOB + u), "type": ["Evidence"], "name": n} for n, u in b["evidence"]],
      "_note": f'Unsigned, self-issued display stub ({b["basis"]}). No proof is attached, so this is not a verifiable credential.'
    }
    if not stub["evidence"]: del stub["evidence"]
    out(f'badges/openbadges/{b["id"]}.json', json.dumps(stub, indent=2, ensure_ascii=False) + "\n")
out("SNIPPETS.md", "\n".join(snips).replace("~~", chr(96)))

def ev_links(b):
    if not b["evidence"]:
        return '<p class="muted">No public document is linked for this personal statement.</p>'
    return '<ul class="ev">' + "".join(f'<li><a href="{E(u)}">{E(n)}</a></li>' for n, u in b["evidence"]) + "</ul>"

cards_c = []
for c in D["contests"]:
    alt = f'Badge: {c["contest"]}, entry {c["entry"]}, status {c["status"]}, {c["date_label"].lower()} {c["date_text"]}'
    st = c["status"].replace(" ", "-")
    cards_c.append(f'''<li class="card">
  <img src="badges/contest/{c["id"]}.svg" width="360" height="214" alt="{E(alt)}">
  <h3>{E(c["contest"])}</h3>
  <p class="entry">{E(c["entry"])}</p>
  <p><span class="pill s-{st}"><span class="dot" aria-hidden="true"></span>{E(c["status"].capitalize())}</span></p>
  <dl><dt>{E(c["date_label"])}</dt><dd><time datetime="{c["date"]}">{E(c["date_text"])}</time></dd><dt>Deadline</dt><dd>{E(c["deadline"])}</dd></dl>
  <p class="note">{E(c["note"])}</p>
  <p><a class="btn" href="{E(c["link"])}">{E(c["link_label"])}<span class="vh"> for {E(c["contest"])}</span></a></p>
</li>''')

def trust_cards(ids):
    res = []
    for b in D["trust"]:
        if b["id"] not in ids: continue
        alt = f'Badge: {b["name"]}, {b["basis"].lower()}, {b["short"]}'
        res.append(f'''<li class="card">
  <img src="badges/trust/{b["id"]}.svg" width="360" height="170" alt="{E(alt)}">
  <h3>{E(b["name"])}</h3>
  <p><span class="pill b-{b["basis"].replace(" ", "-").lower()}">{E(b["basis"])}</span></p>
  <p><strong>Criterion:</strong> {E(b["criterion"])}</p>
  <p><strong>Scope:</strong> {E(b["scope"])}</p>
  <p><strong>Evidence:</strong></p>
  {ev_links(b)}
  <p><strong>Checked:</strong> <time datetime="{b["checked"]}">{E(b["checked"])}</time></p>
  <p class="note"><strong>Limits:</strong> {E(b["limits"])}</p>
  <p><a href="badges/openbadges/{b["id"]}.json">Open Badges 3.0 record<span class="vh"> for {E(b["name"])}</span> (unsigned, self-issued)</a> · <a href="badges/shields/trust-{b["id"]}.svg">Shields-style SVG<span class="vh"> for {E(b["name"])}</span></a></p>
</li>''')
    return "\n".join(res)

practice = [b["id"] for b in D["trust"] if b["group"] == "practice"]
record = [b["id"] for b in D["trust"] if b["group"] == "record"]
identity = [b["id"] for b in D["trust"] if b["group"] == "identity"]

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Badges: contest entries, trust and authority</title>
<meta name="description" content="Contest entry badges and trust and authority badges, each with a checkable criterion and evidence. By Audrey Walter-Evans, Freedom Angel Corp.">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
  <h1>Badges</h1>
  <p class="lead">Contest entries, and the standards behind the work, by Audrey Walter-Evans of Freedom Angel Corp.</p>
  <p>Last checked: <time datetime="{D["as_of"]}">{D["as_of"]}</time> (Mountain Time). Every badge says how it is backed. No badge on this page is a certification, award, contest result or outside endorsement.</p>
  <nav aria-label="Sections"><ul>
    <li><a href="#legend">How to read the badges</a></li>
    <li><a href="#contests">Contest entries</a></li>
    <li><a href="#trust">Trust and authority</a></li>
    <li><a href="#records">Public records</a></li>
    <li><a href="#identity">About the founder</a></li>
    <li><a href="#agents">Bots and agents</a></li>
  </ul></nav>
</header>
<main id="main">
<section id="legend" aria-labelledby="legend-h">
  <h2 id="legend-h">How to read the badges</h2>
  <ul class="legend">
    <li><span class="pill s-submitted"><span class="dot" aria-hidden="true"></span>Submitted</span> The entry was sent to the contest.</li>
    <li><span class="pill s-in-progress"><span class="dot" aria-hidden="true"></span>In progress</span> The entry is built or being built and has not been submitted.</li>
    <li><span class="pill s-upcoming"><span class="dot" aria-hidden="true"></span>Upcoming</span> The submission window has not opened yet.</li>
    <li><span class="pill b-public-record">Public record</span> Anyone can check it in a public file or registry.</li>
    <li><span class="pill b-automated-check">Automated check</span> A named tool was run, on a named date, with the result linked.</li>
    <li><span class="pill b-self-attested">Self-attested</span> A statement by the maker, with evidence linked where there is some.</li>
    <li><span class="pill b-self-described">Self-described</span> A personal statement by the founder.</li>
  </ul>
</section>

<section id="contests" aria-labelledby="contests-h">
  <h2 id="contests-h">Contest entries ({len(D["contests"])})</h2>
  <p>These badges record entries and their status. They do not claim any win, placement or prize.</p>
  <ul class="grid">
{chr(10).join(cards_c)}
  </ul>
</section>

<section id="trust" aria-labelledby="trust-h">
  <h2 id="trust-h">Trust and authority: working standards ({len(practice)})</h2>
  <p>Internal standards, made public. Each badge states its criterion, scope, evidence, check date and limits.</p>
  <ul class="grid">
{trust_cards(practice)}
  </ul>
</section>

<section id="records" aria-labelledby="records-h">
  <h2 id="records-h">Public records ({len(record)})</h2>
  <ul class="grid">
{trust_cards(record)}
  </ul>
</section>

<section id="identity" aria-labelledby="identity-h">
  <h2 id="identity-h">About the founder ({len(identity)})</h2>
  <p>Personal statements, kept apart from the standards badges. They are context, not credentials.</p>
  <ul class="grid">
{trust_cards(identity)}
  </ul>
</section>

<section id="agents" aria-labelledby="agents-h">
  <h2 id="agents-h">Bots and agents</h2>
  <p>Badges for each bot and agent will be shown here once they are published in the standards repository, under <code>Library/badges/</code>. None are published yet.</p>
</section>

<section id="reuse" aria-labelledby="reuse-h">
  <h2 id="reuse-h">Reuse</h2>
  <p>Every badge is an SVG file. Shields-style versions and copy-and-paste Markdown are in <a href="SNIPPETS.md">SNIPPETS.md</a>. The badge data is in <a href="badges.json">badges.json</a>. Design advice is recorded in <a href="Library/council-notes.md">Library/council-notes.md</a>.</p>
</section>
</main>
<footer>
  <p>Freedom Angel Corp, Colorado. Source and license: <a href="https://github.com/midnghtsapphire/badges">github.com/midnghtsapphire/badges</a> (MIT).</p>
</footer>
</body>
</html>
'''
out("index.html", page)
print("built", len(D["contests"]), "contest badges,", len(D["trust"]), "trust badges")
