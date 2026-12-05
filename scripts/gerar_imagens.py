"""Gera as ilustrações SVG das 10 atrações em tickets/static/tickets/img/.
Troque por fotos reais quando quiser (campo "URL da foto" no admin)."""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "tickets/static/tickets/img"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 800, 600
SUN, CORAL, MINT, INK, PAPER = "#ffc93c", "#ff5d5d", "#3ddc97", "#2b1b4a", "#fff8ec"


def wrap(top, bottom, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<circle cx="680" cy="110" r="46" fill="{SUN}" opacity=".9"/>
{body}
<rect y="500" width="{W}" height="100" fill="{INK}"/>
<rect y="500" width="{W}" height="10" fill="{SUN}"/>
</svg>'''


def coaster():
    path = "M20 480 C130 480 150 160 260 160 S350 480 450 480 S560 240 640 240 S730 400 790 400"
    sup = "".join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="500" stroke="{PAPER}" stroke-width="6"/>'
                  for x, y in [(260, 160), (200, 330), (330, 330), (450, 480), (640, 240), (560, 380), (730, 380)])
    return (f'{sup}<path d="{path}" stroke="{SUN}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="{path}" stroke="{INK}" stroke-width="3" fill="none" stroke-dasharray="10 14"/>'
            f'<rect x="236" y="128" width="64" height="30" rx="10" fill="{CORAL}"/>'
            f'<circle cx="252" cy="122" r="9" fill="{PAPER}"/><circle cx="284" cy="122" r="9" fill="{PAPER}"/>'), "#5b3ea8", "#ff8fa3"


def ferris():
    cx, cy, r = 400, 290, 190
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PAPER}" stroke-width="8"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.55}" fill="none" stroke="{PAPER}" stroke-width="4"/>'
    for i in range(10):
        a = i * math.pi / 5
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        s += f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{PAPER}" stroke-width="4"/>'
        s += f'<rect x="{x-22:.0f}" y="{y-8:.0f}" width="44" height="34" rx="8" fill="{[CORAL, SUN, MINT][i % 3]}"/>'
    s += f'<polygon points="{cx},{cy} 290,500 510,500" fill="none" stroke="{PAPER}" stroke-width="8" stroke-linejoin="round"/>'
    return s, "#1f4e8c", "#7fd1ff"


def carousel():
    s = f'<rect x="200" y="440" width="400" height="60" rx="10" fill="{CORAL}"/>'
    for x in (240, 320, 400, 480, 560):
        s += f'<line x1="{x}" y1="220" x2="{x}" y2="440" stroke="{SUN}" stroke-width="8"/>'
    s += f'<polygon points="180,230 400,100 620,230" fill="{SUN}"/>'
    s += "".join(f'<circle cx="{x}" cy="230" r="22" fill="{CORAL}"/>' for x in (240, 320, 400, 480, 560))
    s += f'<rect x="395" y="70" width="10" height="40" fill="{PAPER}"/><polygon points="405,70 450,85 405,100" fill="{MINT}"/>'
    for x, c in ((270, MINT), (400, PAPER), (530, SUN)):
        s += (f'<ellipse cx="{x}" cy="360" rx="42" ry="26" fill="{c}"/><rect x="{x-30}" y="370" width="8" height="48" fill="{c}"/>'
              f'<rect x="{x+22}" y="370" width="8" height="48" fill="{c}"/><circle cx="{x+40}" cy="332" r="16" fill="{c}"/>')
    return s, "#c0397a", "#ffd1a6"


def viking():
    s = f'<polyline points="230,500 400,110 570,500" fill="none" stroke="{PAPER}" stroke-width="12" stroke-linejoin="round"/>'
    s += f'<circle cx="400" cy="110" r="14" fill="{SUN}"/>'
    s += f'<g transform="rotate(-42 400 110)"><line x1="400" y1="110" x2="400" y2="400" stroke="{SUN}" stroke-width="8"/>'
    s += f'<path d="M320 400 Q400 480 480 400 L460 380 L340 380 Z" fill="{CORAL}"/>'
    s += f'<circle cx="370" cy="368" r="12" fill="{PAPER}"/><circle cx="400" cy="368" r="12" fill="{PAPER}"/><circle cx="430" cy="368" r="12" fill="{PAPER}"/></g>'
    s += f'<path d="M120 440 Q400 330 680 440" stroke="{INK}" stroke-width="3" stroke-dasharray="6 10" fill="none" opacity=".4"/>'
    return s, "#0e7c86", "#a8f0d4"


def tower():
    s = f'<rect x="360" y="70" width="80" height="430" fill="{PAPER}"/>'
    for y in range(90, 500, 40):
        s += f'<line x1="360" y1="{y}" x2="440" y2="{y+40}" stroke="{INK}" stroke-width="3"/>'
    s += f'<rect x="330" y="200" width="140" height="46" rx="10" fill="{CORAL}"/>'
    s += "".join(f'<circle cx="{x}" cy="196" r="12" fill="{SUN}"/>' for x in (355, 385, 415, 445))
    s += f'<polygon points="400,40 360,80 440,80" fill="{SUN}"/>'
    s += f'<path d="M290 140 L290 260 M270 240 L290 262 L310 240" stroke="{SUN}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return s, "#2b1b4a", "#c77dff"


def bumper():
    def car(x, c):
        return (f'<rect x="{x}" y="380" width="200" height="80" rx="30" fill="{c}"/>'
                f'<rect x="{x+50}" y="340" width="100" height="50" rx="20" fill="{PAPER}"/>'
                f'<circle cx="{x+100}" cy="325" r="22" fill="{SUN}"/>'
                f'<circle cx="{x+40}" cy="468" r="18" fill="{INK}"/><circle cx="{x+160}" cy="468" r="18" fill="{INK}"/>'
                f'<line x1="{x+100}" y1="340" x2="{x+100}" y2="90" stroke="{INK}" stroke-width="5"/>')
    s = f'<rect x="0" y="80" width="800" height="14" fill="{INK}"/>' + car(110, CORAL) + car(470, MINT)
    s += f'<path d="M395 400 l20 -22 l-6 24 l24 -6 l-22 22" stroke="{SUN}" stroke-width="6" fill="none"/>'
    return s, "#e0457b", "#ffd166"


def ghost():
    s = f'<path d="M280 480 L280 230 Q280 110 400 110 Q520 110 520 230 L520 480 L480 440 L440 480 L400 440 L360 480 L320 440 Z" fill="{PAPER}"/>'
    s += f'<ellipse cx="360" cy="240" rx="20" ry="30" fill="{INK}"/><ellipse cx="440" cy="240" rx="20" ry="30" fill="{INK}"/>'
    s += f'<ellipse cx="400" cy="320" rx="26" ry="36" fill="{INK}"/>'
    s += "".join(f'<polygon points="{x},{y} {x+8},{y+20} {x+28},{y+22} {x+12},{y+34} {x+18},{y+54} {x},{y+42} {x-18},{y+54} {x-12},{y+34} {x-28},{y+22} {x-8},{y+20}" fill="{SUN}"/>'
                 for x, y in ((140, 140), (650, 200), (190, 330)))
    return s, "#1b1033", "#5b3ea8"


def rafting():
    s = ""
    for i, (y, c) in enumerate(((330, "#1e88e5"), (390, "#1565c0"), (450, "#0d47a1"))):
        d = f"M0 {y} " + " ".join(f"Q{x+50} {y-40} {x+100} {y}" for x in range(0, 800, 100)) + f" L800 520 L0 520 Z"
        s += f'<path d="{d}" fill="{c}"/>'
    s += f'<path d="M270 330 Q400 420 530 330 L500 300 L300 300 Z" fill="{CORAL}"/>'
    for x, c in ((340, SUN), (400, MINT), (460, PAPER)):
        s += f'<circle cx="{x}" cy="268" r="18" fill="{c}"/><rect x="{x-14}" y="284" width="28" height="22" rx="8" fill="{c}"/>'
    s += f'<line x1="300" y1="250" x2="250" y2="360" stroke="{INK}" stroke-width="6"/><line x1="500" y1="250" x2="550" y2="360" stroke="{INK}" stroke-width="6"/>'
    return s, "#7fd1ff", "#e0f7ff"


def swings():
    s = f'<rect x="385" y="150" width="30" height="350" fill="{PAPER}"/>'
    s += f'<ellipse cx="400" cy="150" rx="260" ry="46" fill="{CORAL}"/><ellipse cx="400" cy="138" rx="260" ry="46" fill="{SUN}"/>'
    for i in range(7):
        x = 160 + i * 80
        off = (x - 400) * 0.25
        s += f'<line x1="{x}" y1="160" x2="{x+off:.0f}" y2="360" stroke="{PAPER}" stroke-width="3"/>'
        s += f'<rect x="{x+off-18:.0f}" y="360" width="36" height="14" rx="5" fill="{[MINT, CORAL, SUN][i % 3]}"/>'
        s += f'<circle cx="{x+off:.0f}" cy="345" r="11" fill="{PAPER}"/>'
    return s, "#f77f00", "#ffe3a3"


def zipline():
    s = ""
    for x, h in ((40, 330), (130, 280), (640, 400), (730, 360)):
        s += f'<rect x="{x}" y="{500-h*0.5:.0f}" width="16" height="{h*0.5:.0f}" fill="#5d3a1a"/><circle cx="{x+8}" cy="{500-h*0.5:.0f}" r="48" fill="#2e9e5b"/>'
    s += f'<line x1="70" y1="150" x2="760" y2="330" stroke="{INK}" stroke-width="5"/>'
    s += f'<circle cx="70" cy="150" r="9" fill="{SUN}"/><circle cx="760" cy="330" r="9" fill="{SUN}"/>'
    s += f'<line x1="420" y1="263" x2="420" y2="300" stroke="{INK}" stroke-width="5"/><circle cx="420" cy="262" r="10" fill="{SUN}"/>'
    s += f'<circle cx="420" cy="318" r="16" fill="{PAPER}"/><rect x="404" y="334" width="32" height="46" rx="12" fill="{CORAL}"/>'
    s += f'<line x1="410" y1="380" x2="404" y2="420" stroke="{INK}" stroke-width="7"/><line x1="430" y1="380" x2="440" y2="418" stroke="{INK}" stroke-width="7"/>'
    return s, "#2bb673", "#d4fc79"


for slug, fn in {
    "montanha-russa": coaster, "roda-gigante": ferris, "carrossel": carousel, "barco-viking": viking,
    "torre-livre": tower, "bate-bate": bumper, "trem-fantasma": ghost, "rafting": rafting,
    "cadeiras-voadoras": swings, "tirolesa": zipline,
}.items():
    body, top, bottom = fn()
    (OUT / f"{slug}.svg").write_text(wrap(top, bottom, body), encoding="utf-8")
print("ok")
