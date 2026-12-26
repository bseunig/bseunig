# Passe NAME, TAGLINE, STACK und PROJECTS an und führe das Skript erneut aus.
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

NAME = "Benjamin Seunig"
TAGLINE = "Fachinformatiker für Systemintegration in Ausbildung"
STACK = ["macOS", "Windows", "Debian", "Proxmox", "Homebrew", "Git"]
# (Repository, Anzeigename, Hauptsprachen, zwei Zeilen Beschreibung mit je höchstens 42 Zeichen)
PROJECTS = [
    ("factorvpn", "FactorVPN", "Swift · C++",
     ("OpenVPN-Client für macOS, der TOTP-Codes", "bei jeder Anmeldung selbst einsetzt")),
    ("simplemirror", "Simple Mirror", "Kotlin",
     ("Android-App für Spiegeleffekte und", "Foto-Collagen, ganz ohne Internetzugriff")),
    ("gradient-wallpaper", "Nachglühen", "JavaScript",
     ("Erzeugt leuchtende Farbverlauf-Wallpaper", "direkt im Browser")),
    ("mac-setup", "mac-setup", "Shell",
     ("Homebrew-Grundausstattung für meine Macs,", "getrennt nach Arbeit und Privat")),
]

# Alle Grafiken sind 800 Einheiten breit. Die README zeigt die Projektkarten mit 400 px
# (am PC zwei nebeneinander, auf dem Handy untereinander) und den Stack mit 480 px an.
# Schriftgrößen unter 26 wären auf dem Handy kaum noch lesbar.
W = 800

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


def svg(w, h, body, t, cards, title, gap=0):
    # gap: durchsichtiger Rand unten, hält gestapelte Karten auf Abstand
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + gap}" width="{w}" height="{h + gap}" role="img" aria-label="{title}">
  <title>{title}</title>{STYLE}{defs(t, w, h, cards)}
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="28"/></clipPath>
  <g clip-path="url(#frame)">{glass_layers(t, w, h, cards)}
{body}
  </g>
</svg>
"""


def header(t):
    w, h = W, 190
    cards = [(40, 26, 720, 138, 34)]
    body = f"""  <text x="400" y="97" text-anchor="middle" font-family="{FONT}" font-size="54" font-weight="700" letter-spacing="-1.5" fill="{t['text']}">{NAME}</text>
  <text x="400" y="138" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="500" fill="{t['sub']}">{TAGLINE}</text>"""
    return svg(w, h, body, t, cards, f"{NAME} – {TAGLINE}")


def chips(t, items, title):
    size, pad, gap, ch, margin = 28, 30, 18, 64, 34
    rows, used = [[]], 0
    for s in items:
        cw = len(s) * size * 0.58 + pad * 2
        if rows[-1] and used + gap + cw > W - 2 * margin:
            rows.append([])
            used = 0
        used += cw + (gap if rows[-1] else 0)
        rows[-1].append((s, cw))
    h = 2 * margin + len(rows) * ch + (len(rows) - 1) * gap
    cards, labels = [], []
    for i, row in enumerate(rows):
        x = (W - sum(cw for _, cw in row) - gap * (len(row) - 1)) / 2
        y = margin + i * (ch + gap)
        for s, cw in row:
            cards.append((round(x), y, round(cw), ch, 32))
            labels.append(f'  <text x="{x + cw/2:.0f}" y="{y + ch/2 + size*0.36:.0f}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="600" fill="{t["text"]}">{s}</text>')
            x += cw + gap
    return svg(W, h, "\n".join(labels), t, cards, f"{title}: " + ", ".join(items))


def project(t, title, langs, desc):
    w, h = W, 250
    cards = [(24, 22, 752, 206, 34)]
    body = f"""  <text x="60" y="92" font-family="{FONT}" font-size="44" font-weight="700" letter-spacing="-0.5" fill="{t['text']}">{title}</text>
  <text x="740" y="90" text-anchor="end" font-family="{FONT}" font-size="28" font-weight="600" fill="{t['sub']}">{langs}</text>
  <text x="60" y="147" font-family="{FONT}" font-size="30" font-weight="500" fill="{t['sub']}">{desc[0]}</text>
  <text x="60" y="188" font-family="{FONT}" font-size="30" font-weight="500" fill="{t['sub']}">{desc[1]}</text>"""
    return svg(w, h, body, t, cards, f"{title} ({langs}): {' '.join(desc)}", gap=8)


OUT.mkdir(exist_ok=True)
for mode, t in THEMES.items():
    (OUT / f"header-{mode}.svg").write_text(header(t), encoding="utf-8")
    (OUT / f"stack-{mode}.svg").write_text(chips(t, STACK, "Tech-Stack"), encoding="utf-8")
    for repo, name, langs, desc in PROJECTS:
        (OUT / f"project-{repo}-{mode}.svg").write_text(project(t, name, langs, desc), encoding="utf-8")
