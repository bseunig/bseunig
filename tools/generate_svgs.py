# Passe NAME, TAGLINE, STACK, LANGUAGES und PROJECTS an und führe das Skript erneut aus.
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

NAME = "Benjamin Seunig"
TAGLINE = "Fachinformatiker für Systemintegration in Ausbildung"
STACK = ["macOS", "Windows", "Debian", "Proxmox", "Homebrew", "Git"]
LANGUAGES = ["Swift", "Shell", "Objective-C++", "C++", "Python"]
# (Repository, Beschreibung, Hauptsprachen)
PROJECTS = [
    ("factorvpn", "Nativer OpenVPN-Client für macOS, der TOTP-Einmalcodes selbst einsetzt", "Swift · C++"),
    ("mac-setup", "Homebrew-Grundausstattung für meine Macs, mit Profilen für Arbeit und Privat", "Shell"),
]

FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

THEMES = {
    "dark": dict(
        bg1="#0a0f2e", bg2="#161047",
        blobs=["#4f46e5", "#7c3aed", "#2563eb", "#c026d3"], blob_op=0.85,
        glass="#ffffff", glass_op=0.07, stroke_hi=0.6, stroke_lo=0.08,
        shine=0.16, shadow=0.45, text="#ffffff", sub="#c7d2fe",
    ),
    "light": dict(
        bg1="#eef0fc", bg2="#e4e2fb",
        blobs=["#818cf8", "#a78bfa", "#60a5fa", "#f0abfc"], blob_op=0.75,
        glass="#ffffff", glass_op=0.38, stroke_hi=0.95, stroke_lo=0.35,
        shine=0.5, shadow=0.12, text="#1e1b4b", sub="#4338ca",
    ),
}

STYLE = """
  <style>
    .b { transform-box: fill-box; transform-origin: center; animation-timing-function: ease-in-out;
         animation-iteration-count: infinite; animation-direction: alternate; }
    .b1 { animation-name: m1; animation-duration: 18s; }
    .b2 { animation-name: m2; animation-duration: 22s; }
    .b3 { animation-name: m3; animation-duration: 26s; }
    .b4 { animation-name: m4; animation-duration: 20s; }
    @keyframes m1 { to { transform: translate(180px, 60px) scale(1.15); } }
    @keyframes m2 { to { transform: translate(-160px, -40px) scale(0.9); } }
    @keyframes m3 { to { transform: translate(120px, -70px) scale(1.2); } }
    @keyframes m4 { to { transform: translate(-140px, 50px) scale(1.1); } }
    @media (prefers-reduced-motion: reduce) { .b { animation: none; } }
  </style>"""


def defs(t, w, h, cards):
    c = t["blobs"]
    s = max(h, 320)
    blobs = f"""
    <g id="blobs" opacity="{t['blob_op']}">
      <circle class="b b1" cx="{w*0.18:.0f}" cy="{h*0.35:.0f}" r="{s*0.55:.0f}" fill="{c[0]}"/>
      <circle class="b b2" cx="{w*0.62:.0f}" cy="{h*0.2:.0f}" r="{s*0.5:.0f}" fill="{c[1]}"/>
      <circle class="b b3" cx="{w*0.45:.0f}" cy="{h*0.95:.0f}" r="{s*0.5:.0f}" fill="{c[2]}"/>
      <circle class="b b4" cx="{w*0.88:.0f}" cy="{h*0.8:.0f}" r="{s*0.45:.0f}" fill="{c[3]}"/>
    </g>"""
    clip = "".join(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="{r}"/>' for x, y, cw, ch, r in cards)
    return f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="{t['stroke_hi']}"/>
      <stop offset="0.45" stop-color="#fff" stop-opacity="{t['stroke_lo']}"/>
      <stop offset="1" stop-color="#fff" stop-opacity="{t['stroke_hi']*0.5:.2f}"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="{t['shine']}"/>
      <stop offset="0.5" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{s*0.14:.0f}"/></filter>
    <filter id="frost" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{s*0.2:.0f}"/></filter>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feGaussianBlur stdDeviation="18"/></filter>
    <clipPath id="cards">{clip}</clipPath>
    {blobs}
  </defs>"""


def glass_layers(t, w, h, cards):
    shadows = "".join(
        f'<rect x="{x}" y="{y+14}" width="{cw}" height="{ch}" rx="{r}" fill="#000" opacity="{t["shadow"]}" filter="url(#shadow)"/>'
        for x, y, cw, ch, r in cards)
    panes = "".join(
        f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="{r}" fill="url(#shine)"/>'
        f'<rect x="{x+0.75}" y="{y+0.75}" width="{cw-1.5}" height="{ch-1.5}" rx="{r}" fill="none" stroke="url(#edge)" stroke-width="1.5"/>'
        for x, y, cw, ch, r in cards)
    return f"""
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <use href="#blobs" filter="url(#soft)"/>
  {shadows}
  <g clip-path="url(#cards)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <use href="#blobs" filter="url(#frost)"/>
    <rect width="{w}" height="{h}" fill="{t['glass']}" opacity="{t['glass_op']}"/>
  </g>
  {panes}"""


def svg(w, h, body, t, cards, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
  <title>{title}</title>{STYLE}{defs(t, w, h, cards)}
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="28"/></clipPath>
  <g clip-path="url(#frame)">{glass_layers(t, w, h, cards)}
{body}
  </g>
</svg>
"""


def header(t):
    w, h = 1200, 360
    cards = [(170, 80, 860, 200, 40)]
    body = f"""  <text x="600" y="178" text-anchor="middle" font-family="{FONT}" font-size="62" font-weight="700" letter-spacing="-1.5" fill="{t['text']}">{NAME}</text>
  <text x="600" y="228" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="500" fill="{t['sub']}">{TAGLINE}</text>"""
    return svg(w, h, body, t, cards, f"{NAME} – {TAGLINE}")


def chips(t, items, title):
    w, h = 1200, 150
    size, pad, gap, ch = 22, 34, 16, 60
    widths = [len(s) * size * 0.58 + pad * 2 for s in items]
    x = (w - sum(widths) - gap * (len(items) - 1)) / 2
    cards, labels = [], []
    for s, cw in zip(items, widths):
        cards.append((round(x), 45, round(cw), ch, 30))
        labels.append(f'  <text x="{x + cw/2:.0f}" y="{45 + ch/2 + size*0.36:.0f}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="600" fill="{t["text"]}">{s}</text>')
        x += cw + gap
    return svg(w, h, "\n".join(labels), t, cards, f"{title}: " + ", ".join(items))


def project(t, title, desc, langs):
    w, h = 1200, 200
    cards = [(40, 30, 1120, 140, 32)]
    body = f"""  <text x="90" y="92" font-family="{FONT}" font-size="36" font-weight="700" letter-spacing="-0.5" fill="{t['text']}">{title}</text>
  <text x="90" y="134" font-family="{FONT}" font-size="22" font-weight="500" fill="{t['sub']}">{desc}</text>
  <text x="1050" y="92" text-anchor="end" font-family="{FONT}" font-size="20" font-weight="600" fill="{t['sub']}">{langs}</text>
  <text x="1110" y="112" text-anchor="end" font-family="{FONT}" font-size="34" font-weight="400" fill="{t['sub']}">↗</text>"""
    return svg(w, h, body, t, cards, f"Projekt {title}: {desc}")


OUT.mkdir(exist_ok=True)
for mode, t in THEMES.items():
    (OUT / f"header-{mode}.svg").write_text(header(t), encoding="utf-8")
    (OUT / f"stack-{mode}.svg").write_text(chips(t, STACK, "Tech-Stack"), encoding="utf-8")
    (OUT / f"languages-{mode}.svg").write_text(chips(t, LANGUAGES, "Sprachen"), encoding="utf-8")
    for name, desc, langs in PROJECTS:
        (OUT / f"project-{name}-{mode}.svg").write_text(project(t, name, desc, langs), encoding="utf-8")
