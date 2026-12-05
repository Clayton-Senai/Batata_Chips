"""Gera as ilustrações SVG dos 10 habitats em tickets/static/tickets/img/.
Troque por fotos reais quando quiser (campo "URL da foto" no admin)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "tickets/static/tickets/img"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 800, 600
SUN, ORANGE, LEAF, INK, WHITE = "#ffc93c", "#ff7a45", "#7bd88f", "#17352a", "#ffffff"


def wrap(top, bottom, body, ground="#2f6b3f"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<circle cx="90" cy="100" r="46" fill="{SUN}" opacity=".9"/>
{body}
<rect y="510" width="{W}" height="90" fill="{ground}"/><rect y="510" width="{W}" height="8" fill="{LEAF}"/>
</svg>'''


def eye(x, y, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}"/><circle cx="{x}" cy="{y}" r="{r*0.5:.0f}" fill="{INK}"/>'


def tree(x, h=230):
    return (f'<rect x="{x-9}" y="{510-h}" width="18" height="{h}" fill="#6b4423"/>'
            f'<ellipse cx="{x}" cy="{510-h}" rx="95" ry="34" fill="#2e8b57"/>')


def leao():
    s = tree(690, 200)
    s += '<circle cx="400" cy="320" r="170" fill="#b5651d"/><circle cx="400" cy="320" r="140" fill="#c97a2b"/>'
    s += '<circle cx="300" cy="215" r="34" fill="#f2b632"/><circle cx="500" cy="215" r="34" fill="#f2b632"/>'
    s += '<circle cx="400" cy="335" r="105" fill="#f2b632"/>' + eye(358, 310, 13) + eye(442, 310, 13)
    s += '<ellipse cx="400" cy="385" rx="52" ry="38" fill="#ffe7a8"/><polygon points="380,360 420,360 400,385" fill="#3b2314"/>'
    s += '<path d="M400 385 L400 405 M400 405 Q380 425 360 410 M400 405 Q420 425 440 410" stroke="#3b2314" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return s, "#ffd27a", "#ffe9b8"


def girafa():
    s = tree(130, 180)
    s += '<polygon points="365,170 435,170 445,430 345,430" fill="#f2b632"/>'
    s += '<ellipse cx="400" cy="130" rx="62" ry="44" fill="#f2b632"/><ellipse cx="440" cy="148" rx="40" ry="28" fill="#ffe7a8"/>'
    s += '<rect x="372" y="62" width="9" height="40" fill="#8a5a2b"/><circle cx="376" cy="58" r="10" fill="#8a5a2b"/><rect x="415" y="62" width="9" height="40" fill="#8a5a2b"/><circle cx="420" cy="58" r="10" fill="#8a5a2b"/>'
    s += eye(398, 122, 9)
    s += '<ellipse cx="400" cy="460" rx="190" ry="70" fill="#f2b632"/>'
    for x, y, r in ((385, 210, 16), (415, 255, 18), (385, 310, 18), (420, 360, 16), (385, 405, 14), (300, 450, 20), (500, 450, 22), (400, 470, 20)):
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9c5a1f"/>'
    return s, "#8fd3ff", "#dff3ff"


def elefante():
    s = '<ellipse cx="380" cy="370" rx="190" ry="125" fill="#8d99ae"/>'
    s += '<rect x="230" y="440" width="50" height="95" rx="14" fill="#7a869b"/><rect x="450" y="440" width="50" height="95" rx="14" fill="#7a869b"/>'
    s += '<circle cx="560" cy="300" r="95" fill="#8d99ae"/><ellipse cx="480" cy="300" rx="62" ry="95" fill="#a7b2c6"/>'
    s += '<path d="M610 330 Q690 360 670 470 Q665 500 640 480 Q650 400 600 380 Z" fill="#8d99ae"/>'
    s += '<path d="M590 345 Q630 400 610 440" stroke="#f6f0dc" stroke-width="14" fill="none" stroke-linecap="round"/>'
    s += eye(585, 285, 10)
    return s, "#ffd9a0", "#fff1d6"


def pinguim():
    def p(x, y, k):
        return (f'<ellipse cx="{x}" cy="{y}" rx="{85*k:.0f}" ry="{120*k:.0f}" fill="#1d2b3a"/>'
                f'<ellipse cx="{x}" cy="{y+14*k:.0f}" rx="{58*k:.0f}" ry="{95*k:.0f}" fill="#fff"/>'
                f'<circle cx="{x}" cy="{y-110*k:.0f}" r="{52*k:.0f}" fill="#1d2b3a"/>'
                f'<polygon points="{x-14*k:.0f},{y-100*k:.0f} {x+14*k:.0f},{y-100*k:.0f} {x},{y-78*k:.0f}" fill="#ff9f1c"/>'
                f'<circle cx="{x-20*k:.0f}" cy="{y-118*k:.0f}" r="{8*k:.0f}" fill="#fff"/><circle cx="{x+20*k:.0f}" cy="{y-118*k:.0f}" r="{8*k:.0f}" fill="#fff"/>'
                f'<ellipse cx="{x-28*k:.0f}" cy="{y+122*k:.0f}" rx="{26*k:.0f}" ry="{9*k:.0f}" fill="#ff9f1c"/><ellipse cx="{x+28*k:.0f}" cy="{y+122*k:.0f}" rx="{26*k:.0f}" ry="{9*k:.0f}" fill="#ff9f1c"/>')
    s = '<polygon points="0,420 220,330 380,430 800,360 800,520 0,520" fill="#e8f6ff"/>'
    s += p(330, 360, 1.0) + p(540, 410, 0.65)
    return s, "#7fb8e8", "#e6f4ff"


def macaco():
    s = '<line x1="0" y1="140" x2="800" y2="190" stroke="#6b4423" stroke-width="20"/>'
    s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="20" fill="#2e8b57" transform="rotate({r} {x} {y})"/>' for x, y, r in ((90, 150, -20), (180, 120, 25), (650, 185, -25), (730, 205, 20)))
    s += '<ellipse cx="400" cy="440" rx="95" ry="90" fill="#8a5a2b"/><path d="M490 460 Q620 450 600 340 Q590 300 640 300" stroke="#8a5a2b" stroke-width="22" fill="none" stroke-linecap="round"/>'
    s += '<circle cx="290" cy="290" r="38" fill="#8a5a2b"/><circle cx="510" cy="290" r="38" fill="#8a5a2b"/><circle cx="290" cy="290" r="22" fill="#f0c9a0"/><circle cx="510" cy="290" r="22" fill="#f0c9a0"/>'
    s += '<circle cx="400" cy="305" r="115" fill="#8a5a2b"/><ellipse cx="400" cy="335" rx="82" ry="72" fill="#f0c9a0"/>'
    s += eye(362, 300, 13) + eye(438, 300, 13)
    s += '<ellipse cx="400" cy="352" rx="14" ry="9" fill="#5a3a1a"/><path d="M360 380 Q400 410 440 380" stroke="#5a3a1a" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return s, "#9be7a6", "#e4ffd6"


def tigre():
    s = "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="26" fill="#1f7a4d" transform="rotate({r} {x} {y})"/>' for x, y, r in ((80, 430, -30), (140, 480, 10), (720, 420, 30), (670, 490, -10)))
    s += '<circle cx="290" cy="215" r="48" fill="#ff8c2b"/><circle cx="510" cy="215" r="48" fill="#ff8c2b"/><circle cx="290" cy="220" r="26" fill="#ffd9b0"/><circle cx="510" cy="220" r="26" fill="#ffd9b0"/>'
    s += '<ellipse cx="400" cy="320" rx="150" ry="145" fill="#ff8c2b"/>'
    s += '<ellipse cx="400" cy="385" rx="85" ry="62" fill="#fff4e0"/>'
    for d in ("M270 240 L320 270", "M255 300 L310 305", "M270 360 L320 345", "M530 240 L480 270", "M545 300 L490 305", "M530 360 L480 345", "M400 180 L400 230", "M365 185 L375 225", "M435 185 L425 225"):
        s += f'<path d="{d}" stroke="#2b1b14" stroke-width="14" stroke-linecap="round"/>'
    s += eye(345, 300, 13) + eye(455, 300, 13)
    s += '<polygon points="378,350 422,350 400,378" fill="#e86a7a"/><path d="M400 378 L400 398 M400 398 Q380 415 360 402 M400 398 Q420 415 440 402" stroke="#2b1b14" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return s, "#9be7a6", "#2e8b57"


def hipopotamo():
    s = '<rect y="400" width="800" height="200" fill="#2f8fc9"/>'
    s += '<ellipse cx="400" cy="300" rx="215" ry="150" fill="#8e7aa6"/>'
    s += '<circle cx="270" cy="170" r="44" fill="#8e7aa6"/><circle cx="530" cy="170" r="44" fill="#8e7aa6"/><circle cx="270" cy="170" r="22" fill="#e5b7c8"/><circle cx="530" cy="170" r="22" fill="#e5b7c8"/>'
    s += '<circle cx="320" cy="170" r="36" fill="#8e7aa6"/><circle cx="480" cy="170" r="36" fill="#8e7aa6"/>' + eye(320, 170, 14) + eye(480, 170, 14)
    s += '<ellipse cx="400" cy="310" rx="170" ry="110" fill="#a28fb8"/><ellipse cx="340" cy="285" rx="20" ry="26" fill="#5b4a72"/><ellipse cx="460" cy="285" rx="20" ry="26" fill="#5b4a72"/>'
    s += '<path d="M300 360 Q400 400 500 360" stroke="#5b4a72" stroke-width="7" fill="none" stroke-linecap="round"/>'
    s += '<path d="M0 415 Q60 395 120 415 T240 415 T360 415 T480 415 T600 415 T720 415 T840 415 L840 440 L0 440Z" fill="#5db6ea"/>'
    return s, "#bfe8ff", "#eaf8ff"


def reptilario():
    path = "M120 440 C 120 330 330 420 330 330 C 330 240 120 260 180 170 C 230 110 400 150 470 190"
    s = f'<path d="{path}" stroke="#2e8b57" stroke-width="58" fill="none" stroke-linecap="round" transform="translate(60 40)"/>'
    s += f'<path d="{path}" stroke="#ffc93c" stroke-width="10" fill="none" stroke-dasharray="3 40" stroke-linecap="round" transform="translate(60 40)"/>'
    s += '<circle cx="530" cy="230" r="52" fill="#2e8b57"/>' + eye(515, 215, 10) + eye(550, 215, 10)
    s += '<path d="M575 245 L640 255 M640 255 L665 238 M640 255 L665 272" stroke="#e63946" stroke-width="6" fill="none" stroke-linecap="round"/>'
    s += '<ellipse cx="640" cy="470" rx="70" ry="32" fill="#4f9d5a"/><circle cx="690" cy="455" r="18" fill="#4f9d5a"/>'
    return s, "#c3e88d", "#f2ffd1"


def aviario():
    s = '<line x1="60" y1="420" x2="740" y2="420" stroke="#6b4423" stroke-width="22" stroke-linecap="round"/>'
    s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="20" fill="#2e8b57" transform="rotate({r} {x} {y})"/>' for x, y, r in ((90, 400, -25), (170, 440, 20), (700, 400, 25), (630, 445, -20), (700, 150, 40), (110, 130, -40)))
    s += '<ellipse cx="390" cy="320" rx="95" ry="120" fill="#1b1b2a"/><ellipse cx="400" cy="300" rx="55" ry="75" fill="#fff"/>'
    s += '<path d="M310 330 Q250 440 300 470" stroke="#1b1b2a" stroke-width="34" fill="none" stroke-linecap="round"/>'
    s += '<circle cx="420" cy="195" r="62" fill="#1b1b2a"/>' + eye(430, 182, 12)
    s += '<path d="M450 175 Q600 150 640 215 Q600 250 460 235 Z" fill="#ff9f1c"/><path d="M520 180 Q600 185 640 215 Q610 232 540 232 Z" fill="#ffc93c"/><path d="M600 195 Q630 205 640 215 Q625 228 600 228 Z" fill="#1b1b2a"/>'
    s += '<rect x="360" y="425" width="14" height="8" fill="#ff9f1c"/><rect x="400" y="425" width="14" height="8" fill="#ff9f1c"/>'
    return s, "#7fe0c0", "#d9fff0"


def zebra():
    s = '<defs><clipPath id="c"><ellipse cx="400" cy="320" rx="130" ry="170"/></clipPath></defs>'
    s += '<ellipse cx="400" cy="320" rx="130" ry="170" fill="#fff"/>'
    s += '<g clip-path="url(#c)">' + "".join(f'<path d="M{x} 130 Q{x+(30 if x<400 else -30)} 320 {x+(10 if x<400 else -10)} 500" stroke="#111" stroke-width="22" fill="none"/>' for x in (300, 340, 380, 420, 460, 500)) + '</g>'
    s += '<polygon points="310,175 275,85 350,140" fill="#fff" stroke="#111" stroke-width="6"/><polygon points="490,175 525,85 450,140" fill="#fff" stroke="#111" stroke-width="6"/>'
    s += '<rect x="383" y="130" width="34" height="70" fill="#111"/>'
    s += eye(350, 275, 12) + eye(450, 275, 12)
    s += '<ellipse cx="400" cy="425" rx="82" ry="62" fill="#3a3a44"/><ellipse cx="372" cy="425" rx="12" ry="18" fill="#111"/><ellipse cx="428" cy="425" rx="12" ry="18" fill="#111"/>'
    return s, "#ffd9a0", "#fff0cf"


for slug, fn in {"leoes": leao, "girafas": girafa, "elefantes": elefante, "pinguins": pinguim, "macacos": macaco,
                 "tigres": tigre, "hipopotamos": hipopotamo, "reptilario": reptilario, "aviario": aviario, "zebras": zebra}.items():
    body, top, bottom = fn()
    (OUT / f"{slug}.svg").write_text(wrap(top, bottom, body), encoding="utf-8")
print("ok")
