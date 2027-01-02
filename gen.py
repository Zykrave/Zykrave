#!/usr/bin/env python3
"""Generate hybrid Neo-Manga Ink × Astral Tide × OVA Cassette SVG assets (light + dark)
for the Zykrave GitHub profile README."""
import os
import random
from fonts_data import FONT_B64, METRICS
from media_data import MEDIA_WEBP_B64

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)


def text_w(txt, size, weight, spacing=0.0):
    m = METRICS[weight]
    upm, widths = m["upm"], m["widths"]
    total = sum(widths.get(c, upm * 0.5) for c in txt)
    return total / upm * size + spacing * max(len(txt) - 1, 0)


def font_css(weights):
    return "".join(
        f"@font-face{{font-family:'M{w}';src:url(data:font/woff2;base64,{FONT_B64[w]}) format('woff2');}}"
        for w in weights
    )


# ---------- OmniUI 1.0 Theme Tokens (Neo-Manga Ink × Astral Tide × OVA Cassette) ----------
THEMES = {
    "light": dict(
        bg="#EEF1F7",
        surface="#F6F8FC",
        card="#FFFFFF",
        panel="#E8EDF7",
        text="#111827",
        muted="#56607A",
        hair="#26305A",
        hair_soft="#D8DEEA",
        shadow="#1E3A8A",
        shadow_op="0.88",
        stroke_w="2.2",
        # OmniUI 1.0 royal-navy & cobalt accents
        mint="#1E3A8A",
        violet="#3651A8",
        coral="#2B4CB8",
        pink="#4C6EF5",
        amber="#56607A",
        blue="#1E3A8A",
        tone="#1E3A8A",
        scan_op="0.038",
        grid_op="0.06",
    ),
    "dark": dict(
        bg="#0C1020",
        surface="#11162A",
        card="#171D33",
        panel="#11162A",
        text="#E8ECF6",
        muted="#9AA3BC",
        hair="#2A3150",
        hair_soft="#26305A",
        shadow="#8EA6F8",
        shadow_op="0.24",
        stroke_w="1.8",
        # OmniUI 1.0 periwinkle accents
        mint="#8EA6F8",
        violet="#6D86E8",
        coral="#A8BCFB",
        pink="#C3D1FD",
        amber="#7489C8",
        blue="#8EA6F8",
        tone="#8EA6F8",
        scan_op="0.065",
        grid_op="0.09",
    ),
}

# Per-app (light, dark) primary & secondary accents aligned to OmniUI 1.0
ACCENTS = {
    "blue": ("#1E3A8A", "#8EA6F8", "#4C6EF5", "#C3D1FD"),
    "teal": ("#1D4ED8", "#7B9BF8", "#56607A", "#9AA3BC"),
    "indigo": ("#2C3E99", "#98AEFA", "#3B5BDB", "#B8C7FC"),
    "red": ("#263E8F", "#84A0F8", "#56607A", "#B2C2FA"),
    "crimson": ("#1A327A", "#9EB4FB", "#3651A8", "#7489C8"),
    "ink": ("#56607A", "#9AA3BC", "#1E3A8A", "#8EA6F8"),
}


def brush(x, y, w, h, color, cls="", opacity=1):
    """Hand-painted tapered ink stroke (filled path), scaled into a w×h box."""
    sx, sy = w / 200, h / 12
    pts = (
        "M2,7.2 C18,3.6 46,2.2 82,2.4 C122,2.6 162,2.9 191,4.6 C199,5.1 200,7.6 193,8.4 "
        "C160,10.2 118,9.6 84,10.1 C52,10.6 24,11.3 7,10.4 C0,10 -1,8 2,7.2 Z"
    )
    return (
        f'<g class="{cls}" transform="translate({x:.1f},{y:.1f}) scale({sx:.4f},{sy:.4f})">'
        f'<path d="{pts}" fill="{color}" opacity="{opacity}"/></g>'
    )


def sparkle(x, y, r, color, cls="", delay=0):
    d = (
        f"M{x},{y-r} C{x+r*0.14},{y-r*0.14} {x+r*0.14},{y-r*0.14} {x+r},{y} "
        f"C{x+r*0.14},{y+r*0.14} {x+r*0.14},{y+r*0.14} {x},{y+r} "
        f"C{x-r*0.14},{y+r*0.14} {x-r*0.14},{y+r*0.14} {x-r},{y} "
        f"C{x-r*0.14},{y-r*0.14} {x-r*0.14},{y-r*0.14} {x},{y-r} Z"
    )
    return (
        f'<path class="{cls}" style="animation-delay:{delay}s;'
        f'transform-box:fill-box;transform-origin:center" d="{d}" fill="{color}"/>'
    )


def crescent(cx, cy, R, color, extra=""):
    return (
        f'<path {extra} d="M{cx},{cy-R} A{R},{R} 0 1 0 {cx},{cy+R} '
        f'A{R*1.25:.1f},{R*1.25:.1f} 0 0 1 {cx},{cy-R} Z" fill="{color}"/>'
    )


def bolt(x, y, s, color):
    return (
        f'<path transform="translate({x},{y}) scale({s})" '
        f'd="M13,0 L2,16 L10,16 L6,30 L20,11 L12,11 L16,0 Z" fill="{color}"/>'
    )


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(svg)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cassette_reel(cx, cy, r, color, cls="reel"):
    return (
        f'<g class="{cls}">'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="2.6" '
        f'stroke-dasharray="{r*0.42:.1f} {r*0.26:.1f}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.58:.1f}" fill="none" stroke="{color}" stroke-width="1.4" opacity=".55"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.28:.1f}" fill="{color}"/>'
        f'</g>'
    )


# =====================================================================
# HERO (Neo-Manga Ink × Astral Tide × OVA Cassette)
# =====================================================================
def hero(theme):
    t = THEMES[theme]
    W, H = 1200, 396
    FW, FH = W - 10, H - 10
    name_size = 128
    name_w = text_w("Zykrave", name_size, 800, -3)
    nx, ny = 98, 224
    roles = ["Self-taught developer", "Open-source Android apps", "Calm. Sharp. Anime."]

    # Subtle parallax city skyline behind Astral Tide waves
    random.seed(11)
    sky_rects = []
    windows = []
    sx = 0
    heights = [30, 48, 24, 64, 38, 72, 42, 56, 28, 52, 36, 66, 40, 32, 58]
    while sx < 1200:
        for i, h in enumerate(heights):
            bw = 34 if i % 3 == 0 else (28 if i % 2 == 0 else 42)
            sky_rects.append(f'<rect x="{sx}" y="{328-h}" width="{bw}" height="{h+65}" rx="2"/>')
            if i % 2 == 0:
                d = round((i * 0.45) % 4, 2)
                wc = t["mint"] if i % 4 == 0 else (t["pink"] if i % 6 == 0 else t["amber"])
                windows.append(
                    f'<rect class="win" style="animation-delay:{d}s" x="{sx+8}" y="{328-h+12}" width="4" height="6" rx="1" fill="{wc}"/>'
                )
            sx += bw + 6
            if sx >= 600:
                break
        break
    sky_chunk = "".join(sky_rects)
    win_chunk = "".join(windows)

    # Flowing sine wave tile (period = 300px, translated by -300px seamlessly)
    wave_a = (
        "M0,34 Q75,8 150,34 T300,34 T450,34 T600,34 T750,34 T900,34 T1050,34 T1200,34 T1350,34 T1500,34 V110 H0 Z"
    )
    wave_b = (
        "M0,42 Q75,18 150,42 T300,42 T450,42 T600,42 T750,42 T900,42 T1050,42 T1200,42 T1350,42 T1500,42 V110 H0 Z"
    )

    # OVA equalizer bars (7 bars, cleanly grounded on same baseline under cassette deck)
    eq_colors = [t["mint"], t["violet"], t["pink"], t["amber"], t["mint"], t["coral"], t["violet"]]
    eq_bars = "".join(
        f'<rect class="eq" style="animation-delay:{i*0.13:.2f}s;animation-duration:{0.85+(i%3)*0.22:.2f}s" '
        f'x="{786+i*22}" y="232" width="14" height="62" rx="3" fill="{eq_colors[i]}"/>'
        for i in range(7)
    )

    # Rising Astral Tide bioluminescent orbs
    orbs = "".join(
        f'<circle class="orb" style="animation-delay:{d}s" cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
        for cx, cy, r, d, col in [
            (720, 318, 4.5, 0.0, t["mint"]),
            (840, 336, 3.2, 1.4, t["coral"]),
            (960, 324, 5.0, 2.7, t["violet"]),
            (1080, 338, 3.8, 3.9, t["pink"]),
            (1140, 310, 2.8, 0.8, t["mint"]),
            (610, 332, 3.6, 2.1, t["amber"]),
        ]
    )

    # Rotating role labels
    role_txt = "".join(
        f'<text class="role r{i}" x="{nx+4}" y="{ny+78}" font-family="M700" font-size="27" fill="{t["mint"]}">{esc(r)}</text>'
        for i, r in enumerate(roles)
    )

    # Twinkling stars in right sky panel
    stars = (
        sparkle(736, 62, 9, t["coral"], "tw", 0.0)
        + sparkle(1142, 68, 7, t["mint"], "tw", 1.1)
        + sparkle(858, 48, 5.5, t["pink"], "tw", 2.0)
        + sparkle(1124, 224, 6.5, t["violet"], "tw", 0.6)
        + sparkle(708, 178, 5, t["amber"], "tw", 1.7)
    )

    sky_op = "0.10" if theme == "light" else "0.15"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Zykrave — Quiet souls see the loudest stories">
<style>{font_css((300,400,700,800))}
.up{{animation:up .75s cubic-bezier(.2,.8,.2,1) both}}
.up2{{animation:up .75s cubic-bezier(.2,.8,.2,1) .08s both}}
.up3{{animation:up .75s cubic-bezier(.2,.8,.2,1) .16s both}}
@keyframes up{{from{{transform:translateY(8px)}}to{{transform:none}}}}
.draw{{animation:draw .85s cubic-bezier(.6,0,.2,1) both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.role{{opacity:0;animation:role 9s infinite}}
.r0{{opacity:1}}
.r1{{animation-delay:3s}} .r2{{animation-delay:6s}}
@keyframes role{{0%{{opacity:0;transform:translateY(6px)}}6%,28%{{opacity:1;transform:none}}34%,100%{{opacity:0;transform:translateY(-6px)}}}}
.chromA{{opacity:0;animation:chromA 5.2s steps(1) infinite}}
.chromB{{opacity:0;animation:chromB 5.2s steps(1) infinite}}
@keyframes chromA{{0%,89%,100%{{opacity:0;transform:none}}91%{{opacity:.85;transform:translate(-4px,1.5px)}}94%{{opacity:.5;transform:translate(3px,-1px)}}}}
@keyframes chromB{{0%,89%,100%{{opacity:0;transform:none}}91%{{opacity:.85;transform:translate(4px,-1.5px)}}94%{{opacity:.5;transform:translate(-3px,1px)}}}}
.tw{{animation:tw 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.28;transform:scale(.7)}}50%{{opacity:1;transform:scale(1.08)}}}}
.moon{{animation:float 6.5s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
.reel{{animation:spin 4.2s linear infinite;transform-box:fill-box;transform-origin:center}}
.orbit{{animation:spin 18s linear infinite;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.eq{{animation:eq 1s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center bottom}}
@keyframes eq{{0%{{transform:scaleY(.22)}}55%{{transform:scaleY(1)}}100%{{transform:scaleY(.42)}}}}
.blink{{animation:blink 1.5s steps(1) infinite}}
@keyframes blink{{0%,54%{{opacity:1}}55%,100%{{opacity:.18}}}}
.win{{opacity:.25;animation:win 4.5s steps(1) infinite}}
@keyframes win{{0%,58%{{opacity:.18}}59%,100%{{opacity:.9}}}}
.track{{animation:track 6s linear infinite}}
@keyframes track{{0%{{transform:translateY(-30px);opacity:0}}18%{{opacity:.24}}80%{{opacity:.16}}100%{{transform:translateY(400px);opacity:0}}}}
.comet{{animation:comet 4.6s ease-in infinite}}
.comet2{{animation:comet 5.8s ease-in 2.2s infinite}}
@keyframes comet{{0%{{transform:translate(160px,-90px);opacity:0}}12%{{opacity:1}}42%{{transform:translate(-340px,210px);opacity:0}}100%{{opacity:0}}}}
.waveA{{animation:wave 7.5s linear infinite}}
.waveB{{animation:wave 11s linear infinite reverse}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-300px)}}}}
.sky{{animation:sky 22s linear infinite}}
@keyframes sky{{from{{transform:translateX(0)}}to{{transform:translateX(-600px)}}}}
.orb{{animation:orb 6s ease-in-out infinite}}
@keyframes orb{{0%{{transform:translateY(12px) scale(.7);opacity:0}}25%{{opacity:.85}}75%{{opacity:.55}}100%{{transform:translateY(-145px) scale(1.1);opacity:0}}}}
.zap{{animation:zap 3.8s ease-in-out 1.4s infinite;transform-box:fill-box;transform-origin:center}}
@keyframes zap{{0%,88%,100%{{transform:none}}92%{{transform:rotate(-13deg) scale(1.16)}}96%{{transform:rotate(8deg)}}}}
.btrace{{stroke-dasharray:260 2840;animation:btrace 7s linear infinite}}
.btrace2{{stroke-dasharray:180 2920;animation:btrace 7s linear infinite reverse}}
@keyframes btrace{{to{{stroke-dashoffset:-3100}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.up,.up2,.up3,.r0{{opacity:1 !important}}.r1,.r2,.chromA,.chromB{{opacity:0 !important}}.draw{{clip-path:none !important}}}}
</style>
<defs>
  <pattern id="tone" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.35" fill="{t["tone"]}"/></pattern>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="4" y2="0" stroke="{t["text"]}" stroke-opacity="{t["scan_op"]}" stroke-width="1"/></pattern>
  <radialGradient id="aura1" cx="0.78" cy="0.28" r="0.48"><stop offset="0%" stop-color="{t["violet"]}" stop-opacity=".28"/><stop offset="100%" stop-color="{t["violet"]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="aura2" cx="0.18" cy="0.82" r="0.45"><stop offset="0%" stop-color="{t["mint"]}" stop-opacity=".22"/><stop offset="100%" stop-color="{t["mint"]}" stop-opacity="0"/></radialGradient>
  <linearGradient id="cometG" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{t["coral"]}" stop-opacity="0"/><stop offset="100%" stop-color="{t["coral"]}" stop-opacity="1"/></linearGradient>
  <linearGradient id="cometG2" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{t["mint"]}" stop-opacity="0"/><stop offset="100%" stop-color="{t["mint"]}" stop-opacity="1"/></linearGradient>
  <mask id="crescent"><rect width="{FW}" height="{FH}" fill="#fff"/><circle cx="1090" cy="112" r="44" fill="#000"/></mask>
  <clipPath id="frame"><rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="22"/></clipPath>
</defs>

<!-- Neo-Manga Ink hard offset shadow -->
<rect x="8.5" y="8.5" width="{FW}" height="{FH}" rx="22" fill="{t["shadow"]}" opacity="{t["shadow_op"]}"/>

<g clip-path="url(#frame)">
  <rect x="1.5" y="1.5" width="{FW}" height="{FH}" fill="{t["bg"]}"/>
  <!-- Astral Tide aurora washes -->
  <rect width="{FW}" height="{FH}" fill="url(#aura1)"/>
  <rect width="{FW}" height="{FH}" fill="url(#aura2)"/>

  <!-- Neo-Manga diagonal halftone panel split -->
  <polygon points="695,0 {FW},0 {FW},{FH} 615,{FH}" fill="{t["surface"]}" opacity=".55"/>
  <polygon points="695,0 {FW},0 {FW},{FH} 615,{FH}" fill="url(#tone)" opacity=".14"/>
  <line x1="695" y1="0" x2="615" y2="{FH}" stroke="{t["mint"]}" stroke-width="2" opacity=".55"/>

  <!-- Shooting comets -->
  <g class="comet">
    <line x1="1010" y1="28" x2="930" y2="78" stroke="url(#cometG)" stroke-width="3" stroke-linecap="round"/>
    <circle cx="930" cy="78" r="3.6" fill="{t["coral"]}"/>
  </g>
  <g class="comet2">
    <line x1="1135" y1="62" x2="1068" y2="104" stroke="url(#cometG2)" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="1068" cy="104" r="2.6" fill="{t["mint"]}"/>
  </g>

  <!-- Floating crescent moon + dashed orbital ring -->
  <g class="moon">
    <circle cx="1068" cy="128" r="46" fill="{t["violet"]}" mask="url(#crescent)" opacity=".92"/>
  </g>
  <g transform="translate(1068,128)">
    <g class="orbit">
      <circle r="68" fill="none" stroke="{t["mint"]}" stroke-width="1.5" stroke-dasharray="16 10 4 10" opacity=".52"/>
    </g>
  </g>

  <!-- Scrolling parallax skyline (subtle atmospheric backdrop) -->
  <g class="sky" opacity="{sky_op}" fill="{t["text"]}">
    <g>{sky_chunk}</g><g>{win_chunk}</g>
    <g transform="translate(600,0)">{sky_chunk}</g><g transform="translate(600,0)">{win_chunk}</g>
    <g transform="translate(1200,0)">{sky_chunk}</g><g transform="translate(1200,0)">{win_chunk}</g>
  </g>

  <!-- OVA Cassette Deck module (right panel) -->
  <g transform="translate(756,86)">
    <rect x="4" y="4" width="218" height="122" rx="14" fill="{t["shadow"]}" opacity="{ "0.28" if theme=="dark" else "0.7" }"/>
    <rect width="218" height="122" rx="14" fill="{t["card"]}" stroke="{t["hair"]}" stroke-width="2"/>
    <rect x="14" y="14" width="190" height="22" rx="6" fill="{t["panel"]}" stroke="{t["hair_soft"]}" stroke-width="1.2"/>
    <circle class="blink" cx="28" cy="25" r="4.5" fill="{t["pink"]}"/>
    <text x="40" y="29" font-family="M700" font-size="11" letter-spacing="1.8" fill="{t["pink"]}">REC · SIDE A</text>
    <text x="194" y="29" text-anchor="end" font-family="M700" font-size="11" letter-spacing="1.2" fill="{t["muted"]}">EP.01</text>
    {cassette_reel(68, 72, 24, t["amber"])}
    {cassette_reel(150, 72, 24, t["pink"])}
    <rect x="44" y="102" width="130" height="8" rx="4" fill="{t["mint"]}" opacity=".6"/>
  </g>

  <!-- Bouncing OVA audio equalizer -->
  <g opacity=".92">{eq_bars}</g>

  <!-- Bioluminescent rising orbs -->
  {orbs}

  <!-- Astral Tide dual flowing sine waves -->
  <g transform="translate(0,312)" opacity=".22"><path class="waveB" d="{wave_b}" fill="{t["violet"]}"/></g>
  <g transform="translate(0,324)" opacity=".32"><path class="waveA" d="{wave_a}" fill="{t["mint"]}"/></g>

  <!-- Subtle CRT scanlines + sweeping VHS tracking bar -->
  <rect width="{FW}" height="{FH}" fill="url(#scan)"/>
  <rect class="track" x="0" y="0" width="{FW}" height="24" fill="{t["mint"]}" opacity=".16"/>

  {stars}

  <!-- Left manga vertical margin strip -->
  <text x="42" y="{FH/2}" transform="rotate(-90 42 {FH/2})" text-anchor="middle" font-family="M700" font-size="12" letter-spacing="4" fill="{t["muted"]}">SIDE A — ZYKRAVE</text>
  <line x1="64" y1="54" x2="64" y2="{FH-54}" stroke="{t["hair_soft"]}" stroke-width="1.6"/>

  <!-- Hero typography (always crisp & visible from frame 0) -->
  <g class="up">
    <text x="{nx+4}" y="{ny-118}" font-family="M700" font-size="15" letter-spacing="5" fill="{t["muted"]}">HELLO, WORLD — I'M</text>
  </g>
  <g class="draw">{brush(nx-6, ny+16, name_w+26, 14, t["mint"], opacity=.9)}</g>
  <g class="up2">
    <text class="chromA" x="{nx}" y="{ny}" font-family="M800" font-size="{name_size}" letter-spacing="-3" fill="{t["pink"]}">Zykrave</text>
    <text class="chromB" x="{nx}" y="{ny}" font-family="M800" font-size="{name_size}" letter-spacing="-3" fill="{t["mint"]}">Zykrave</text>
    <text x="{nx}" y="{ny}" font-family="M800" font-size="{name_size}" letter-spacing="-3" fill="{t["text"]}">Zykrave</text>
  </g>
  <g class="up2"><g class="zap">{bolt(nx+name_w+18, ny-94, 1.55, t["coral"])}</g></g>
  {role_txt}
  <g class="up3">
    <text x="{nx+4}" y="{ny+120}" font-family="M400" font-size="18" fill="{t["text"]}" opacity=".88">“Quiet souls see the loudest stories.”</text>
  </g>
</g>

<!-- Outer comic border + counter-orbiting glowing border trace -->
<rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="22" fill="none" stroke="{t["hair"]}" stroke-width="{t["stroke_w"]}"/>
<rect class="btrace" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="22" fill="none" stroke="{t["mint"]}" stroke-width="3" stroke-linecap="round"/>
<rect class="btrace2" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="22" fill="none" stroke="{t["pink"]}" stroke-width="2.5" stroke-linecap="round"/>
</svg>'''
    save(f"hero-{theme}.svg", svg)


# =====================================================================
# SECTION HEADERS (now includes dedicated 03 App Downloads!)
# =====================================================================
SECTIONS = [
    ("about", "01", "About Me", "mint"),
    ("projects", "02", "Projects", "violet"),
    ("downloads", "03", "App Downloads", "coral"),
    ("stack", "04", "Tech Stack", "pink"),
    ("stats", "05", "GitHub Stats", "mint"),
    ("achievements", "06", "Achievements", "violet"),
    ("contributors", "07", "Contributors", "coral"),
    ("support", "08", "Support My Work", "amber"),
]


def header(theme, key, num, title, accent_key):
    t = THEMES[theme]
    a = t[accent_key]
    W, H = 1200, 108
    # Comic badge around number
    nb_w = 78
    tx = 22 + nb_w + 26
    tw = text_w(title, 36, 800, -0.5)
    line_x = tx + tw + 68
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">
<style>{font_css((300,700,800))}
.draw{{animation:draw 1.1s cubic-bezier(.6,0,.2,1) .18s both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.tw{{animation:tw 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.7)}}50%{{opacity:1;transform:scale(1.1)}}}}
.reel{{animation:spin 6s linear infinite;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.pulse{{animation:pulse 2.2s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pulse{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(2.5)}}}}
.slide{{animation:slide 4s ease-in-out infinite}}
@keyframes slide{{0%,100%{{transform:translateX(0);opacity:.4}}50%{{transform:translateX(140px);opacity:1}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.draw{{clip-path:none !important}}}}
</style>
<!-- Manga offset number stamp -->
<rect x="26" y="25" width="{nb_w}" height="58" rx="12" fill="{a}" opacity="{ '0.32' if theme=='dark' else '0.88' }"/>
<rect x="22" y="21" width="{nb_w}" height="58" rx="12" fill="{t["card"]}" stroke="{t["hair"]}" stroke-width="2"/>
<text x="{22 + nb_w/2}" y="61" text-anchor="middle" font-family="M800" font-size="28" letter-spacing="1" fill="{a if theme=='dark' else t['text']}">{num}</text>

<!-- Title + animated brush wipe -->
<g class="draw">{brush(tx-4, 67, tw+18, 13, a, opacity=.88)}</g>
<text x="{tx}" y="61" font-family="M800" font-size="36" letter-spacing="-0.5" fill="{t["text"]}">{esc(title)}</text>
{sparkle(tx+tw+26, 34, 9, a, "tw")}
<circle class="pulse" cx="{tx+tw+48}" cy="52" r="4" fill="{a}"/>
<circle cx="{tx+tw+48}" cy="52" r="4" fill="{a}"/>

<!-- Hairline track with sliding comet glint + mini spinning reel -->
<line x1="{line_x}" y1="52" x2="{W-72}" y2="52" stroke="{t["hair_soft"]}" stroke-width="2"/>
<rect class="slide" x="{line_x}" y="50.5" width="70" height="3" rx="1.5" fill="{a}"/>
{cassette_reel(W-42, 52, 13, a)}
</svg>'''
    save(f"h-{key}-{theme}.svg", svg)


# =====================================================================
# PROJECT CARDS (all 9 managed cleanly in gen.py!)
# =====================================================================
def ill(kind, a, b, card, muted):
    s = f'fill="none" stroke="{a}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    sb = f'fill="none" stroke="{b}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    soft = f'fill="{a}" fill-opacity=".18"'
    if kind == "anirumy":
        return (
            f'<rect x="8" y="20" width="70" height="50" rx="9" {soft}/>'
            f'<rect x="8" y="20" width="70" height="50" rx="9" {s}/>'
            f'<path class="subp" d="M37,35 L52,45 L37,55 Z" fill="{a}"/>'
            f'<path d="M30,82 H56" {s}/>'
            f'<rect x="70" y="52" width="24" height="30" rx="5" fill="{card}"/>'
            f'<rect x="70" y="52" width="24" height="30" rx="5" {sb}/>'
            f'<path d="M74,76 L80,68 L84,72 L90,64" {sb}/>'
            + sparkle(88, 16, 9, b, "tw", 0.2)
        )
    if kind == "toolix":
        return (
            f'<rect class="tileA" x="12" y="12" width="34" height="34" rx="10" {soft}/>'
            f'<rect x="12" y="12" width="34" height="34" rx="10" {s}/>'
            f'<rect x="54" y="12" width="34" height="34" rx="10" {sb}/>'
            f'<rect x="12" y="54" width="34" height="34" rx="10" {sb}/>'
            f'<rect class="tileB" x="54" y="54" width="34" height="34" rx="10" {soft}/>'
            f'<rect x="54" y="54" width="34" height="34" rx="10" {s}/>'
            f'<path d="M22,29 H36 M29,22 V36" {s}/><circle cx="71" cy="29" r="7" {sb}/>'
            f'<path d="M22,71 L36,71 M22,64 L32,64 M22,78 L30,78" {sb}/>'
            f'<path d="M64,78 L71,62 L78,78" {s}/>'
        )
    if kind == "nekoumy":
        return (
            f'<path d="M50,34 C38,26 22,25 10,29 V80 C22,76 38,77 50,84 C62,77 78,76 90,80 V29 C78,25 62,26 50,34 Z" {soft}/>'
            f'<path d="M50,34 C38,26 22,25 10,29 V80 C22,76 38,77 50,84 C62,77 78,76 90,80 V29 C78,25 62,26 50,34 Z" {s}/>'
            f'<path d="M50,34 V84" {s}/>'
            f'<path d="M38,27 L42,13 L50,24 L58,13 L62,27" {sb}/>'
            f'<path d="M20,44 C28,42 34,42 40,45 M20,56 C28,54 34,54 40,57 M60,45 C66,42 72,42 80,44 M60,57 C66,54 72,54 80,56" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/>'
            + sparkle(84, 16, 7, b, "tw", 0.5)
        )
    if kind == "yorune":
        return (
            f'<circle cx="30" cy="74" r="11" {soft}/>'
            f'<circle cx="30" cy="74" r="11" {s}/><circle cx="68" cy="66" r="11" {s}/>'
            f'<path d="M41,74 V26 L79,18 V66" {s}/><path d="M41,38 L79,30" {s}/>'
            + crescent(88, 20, 11, b, 'class="tw"')
        )
    if kind == "kakushi":
        keys = "".join(
            f'<rect class="key" style="animation-delay:{((idx)*0.18):.2f}s" x="{x}" y="{y}" width="8" height="7" rx="2" fill="{a}"/>'
            for idx, (y, x) in enumerate(
                [(y, x) for y in (56, 68) for x in (18, 30, 42, 54, 66, 78) if not (y == 68 and x in (30, 42, 54, 66))]
            )
        )
        return (
            f'<rect x="8" y="46" width="84" height="42" rx="9" {soft}/>'
            f'<rect x="8" y="46" width="84" height="42" rx="9" {s}/>'
            + keys
            + f'<rect x="30" y="68" width="44" height="7" rx="2" fill="{b}" opacity=".85"/>'
            f'<path d="M42,30 V22 A8,8 0 0 1 58,22 V30" {sb}/>'
            f'<rect x="36" y="28" width="28" height="20" rx="5" fill="{card}"/>'
            f'<rect x="36" y="28" width="28" height="20" rx="5" {sb}/>'
            f'<circle cx="50" cy="38" r="2.8" fill="{b}"/>'
        )
    if kind == "tsubaky":
        petals = "".join(
            f'<g transform="rotate({deg} 50 50)"><path d="M50,46 C34,38 34,14 50,14 C66,14 66,38 50,46 Z" fill="{a}" fill-opacity=".14" stroke="{a}" stroke-width="2.5" stroke-linejoin="round"/></g>'
            for deg in (0, 72, 144, 216, 288)
        )
        return (
            f'<g class="petalSpin">{petals}'
            f'<circle cx="50" cy="50" r="8" fill="{b}" fill-opacity=".35" stroke="{b}" stroke-width="2.5"/></g>'
        )
    if kind == "qelun":
        return (
            f'<rect x="10" y="16" width="80" height="66" rx="10" {soft}/>'
            f'<rect x="10" y="16" width="80" height="66" rx="10" {s}/>'
            f'<path d="M10,70 L34,48 L50,62 L62,52 L90,74" {s}/>'
            + crescent(70, 36, 10, b, 'class="tw"')
            + f'<rect x="22" y="88" width="56" height="4" rx="2" fill="{a}" opacity=".55"/>'
        )
    if kind == "wifumi":
        return (
            f'<path class="arc3" d="M14,44 A52,52 0 0 1 86,44" {s}/>'
            f'<path class="arc2" d="M26,56 A36,36 0 0 1 74,56" {sb}/>'
            f'<path class="arc1" d="M38,68 A19,19 0 0 1 62,68" {s}/>'
            f'<circle cx="50" cy="80" r="6" fill="{a}"/>'
            f'<circle class="subp" cx="50" cy="80" r="14" {soft}/>'
        )
    if kind == "kuro":
        return (
            f'<rect x="10" y="22" width="80" height="18" rx="5" {soft}/>'
            f'<rect x="10" y="22" width="80" height="18" rx="5" {s}/>'
            f'<path d="M16,40 V76 A6,6 0 0 0 22,82 H78 A6,6 0 0 0 84,76 V40" {s}/>'
            f'<path d="M40,54 H60" {sb}/>'
        )
    return ""


PROJECTS = [
    dict(
        key="anirumy", n="01", name="Anirumy", meta="KOTLIN · ANDROID · ANILIST",
        accent="blue", status="active", repo=True,
        desc=["Android AniList client — a fork of AniHyou", "with a brand-new Gallery tab."],
    ),
    dict(
        key="toolix", n="02", name="ToolixHub", meta="ANDROID · OFFLINE · UTILITIES",
        accent="teal", status="active", repo=True,
        desc=["All-in-one offline multitool for Android.", "Many handy tools, zero internet needed."],
    ),
    dict(
        key="nekoumy", n="03", name="Nekoumy", meta="ANDROID · READER",
        accent="indigo", status="dev", repo=False,
        desc=["A calm, focused book reader for Android.", "Built for long reading sessions."],
    ),
    dict(
        key="yorune", n="04", name="Yorune", meta="ANDROID · MEDIA PLAYER",
        accent="red", status="active", repo=True,
        desc=["Music and video player for Android", "with a quiet, night-time feel."],
    ),
    dict(
        key="kakushi", n="05", name="Kakushi-board", meta="ANDROID · KEYBOARD",
        accent="indigo", status="active", repo=True,
        desc=["A privacy-focused keyboard for Android.", "What you type stays on your device."],
    ),
    dict(
        key="tsubaky", n="06", name="Tsubaky", meta="ANDROID · ANILIST CLIENT",
        accent="crimson", status="active", repo=True,
        desc=["Anime and manga tracking with", "AniList and MyAnimeList."],
    ),
    dict(
        key="qelun", n="07", name="Qelun-Gallery", meta="ANDROID · PHOTOS · VIDEOS",
        accent="blue", status="dev", repo=False,
        desc=["Photo and video gallery for Android", "with a quiet, lunar atmosphere."],
    ),
    dict(
        key="wifumi", n="08", name="WIFUMI", meta="ANDROID · NETWORK TOOLS",
        accent="teal", status="dev", repo=False,
        desc=["Speed test, Wi-Fi analyzer and", "network tools in one app."],
    ),
    dict(
        key="kuro", n="09", name="Kuro", meta="ANDROID · ANIYOMI FORK",
        accent="ink", status="archived", repo=False,
        desc=["Anime and manga app based on Aniyomi.", "No longer maintained."],
    ),
]
STATUS = {"active": "ACTIVE", "dev": "IN DEVELOPMENT", "planned": "PLANNED", "archived": "ARCHIVED"}


def card(theme, p, idx=0):
    t = THEMES[theme]
    W, H = 600, 392
    FW, FH = W - 9, H - 9
    ai = 0 if theme == "light" else 1
    a = ACCENTS[p["accent"]][ai]
    b = ACCENTS[p["accent"]][ai + 2]
    st = p["status"]
    dot = t["pink"] if st == "active" else (a if st == "dev" else t["muted"])
    label = STATUS[st]
    lw = text_w(label, 12, 700, 2.2)
    pill_w = lw + 38
    title_w = text_w(p["name"], 32, 800, -0.5)
    cta = "View repository  →" if p["repo"] else ("Archived  ·  source on GitHub" if st == "archived" else "Coming soon")
    cta_col = a if p["repo"] else t["muted"]
    desc = "".join(
        f'<text x="32" y="{292 + i*25}" font-family="M400" font-size="17" fill="{t["muted"]}">{esc(d)}</text>'
        for i, d in enumerate(p["desc"])
    )
    # Offset animation delays per card so the grid feels alive and organic
    d_off = round((idx % 6) * 0.65, 2)
    wave_p = "M0,18 Q50,2 100,18 T200,18 T300,18 T400,18 T500,18 T600,18 T700,18 T800,18 V50 H0 Z"
    android_w = text_w("ANDROID", 11, 700, 1.6) + 22

    # Mini OVA equalizer bars (3 bars next to title on right)
    eq_mini = (
        f'<g opacity="{ "0.85" if st != "archived" else "0.3" }">'
        f'<rect class="eqm" style="animation-delay:{d_off}s" x="524" y="212" width="7" height="20" rx="2" fill="{a}"/>'
        f'<rect class="eqm" style="animation-delay:{d_off+0.25:.2f}s" x="534" y="206" width="7" height="26" rx="2" fill="{b}"/>'
        f'<rect class="eqm" style="animation-delay:{d_off+0.45:.2f}s" x="544" y="216" width="7" height="16" rx="2" fill="{t["amber"]}"/>'
        f'</g>'
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p["name"])} — {label.lower()}">
<style>{font_css((300,400,700,800))}
.pulse{{animation:pulse 1.9s ease-out {d_off}s infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pulse{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(2.7)}}}}
.subp{{animation:subp 2.4s ease-in-out {d_off}s infinite;transform-box:fill-box;transform-origin:center}}
@keyframes subp{{0%,100%{{transform:scale(1);opacity:1}}50%{{transform:scale(1.12);opacity:.78}}}}
.tw{{animation:tw 2.8s ease-in-out {d_off}s infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.7)}}50%{{opacity:1;transform:scale(1.1)}}}}
.ill{{animation:bob 5.5s ease-in-out {d_off}s infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}
.draw{{animation:draw 1.1s cubic-bezier(.6,0,.2,1) .15s both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.btrace{{stroke-dasharray:190 1760;animation:btrace 5.5s linear {d_off}s infinite}}
.btrace2{{stroke-dasharray:140 1810;animation:btrace 5.5s linear {d_off}s infinite reverse}}
@keyframes btrace{{to{{stroke-dashoffset:-1950}}}}
.shine{{animation:shine 5s ease-in-out {d_off}s infinite}}
@keyframes shine{{0%{{transform:translateX(-180px);opacity:0}}28%{{opacity:.18}}55%{{opacity:0}}100%{{transform:translateX(700px);opacity:0}}}}
.wave{{animation:wave 8s linear {d_off}s infinite}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-200px)}}}}
.eqm{{animation:eqm 1s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center bottom}}
@keyframes eqm{{0%{{transform:scaleY(.28)}}55%{{transform:scaleY(1)}}100%{{transform:scaleY(.5)}}}}
.petalSpin{{animation:spin 18s linear infinite;transform-box:fill-box;transform-origin:center}}
.orbRing{{animation:spin 14s linear infinite;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.key{{opacity:.45;animation:key 2.6s ease-in-out infinite}}
@keyframes key{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.arc1{{animation:arc 2.4s ease-in-out 0s infinite}}
.arc2{{animation:arc 2.4s ease-in-out .35s infinite}}
.arc3{{animation:arc 2.4s ease-in-out .7s infinite}}
@keyframes arc{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.meter{{animation:meter 3.2s ease-in-out {d_off}s infinite alternate;transform-box:fill-box;transform-origin:left center}}
@keyframes meter{{from{{transform:scaleX(.32)}}to{{transform:scaleX(1)}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.draw{{clip-path:none !important}}}}
</style>
<defs>
  <pattern id="ctone" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{a}"/></pattern>
  <clipPath id="cardClip"><rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20"/></clipPath>
  <clipPath id="panel"><rect x="16" y="16" width="{FW-29}" height="168" rx="14"/></clipPath>
</defs>

<!-- Neo-Manga Ink hard offset shadow -->
<rect x="7.5" y="7.5" width="{FW}" height="{FH}" rx="20" fill="{a if theme=='dark' else t['shadow']}" opacity="{ '0.28' if theme=='dark' else '0.92' }"/>

<g clip-path="url(#cardClip)">
  <!-- Card base -->
  <rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="{t["card"]}"/>

  <!-- Diagonal shimmer sweep (OVA / holographic gloss) -->
  <rect class="shine" x="0" y="0" width="110" height="{H}" fill="{a}" opacity=".14" transform="skewX(-22)"/>

  <!-- Upper illustration panel -->
  <g clip-path="url(#panel)">
    <rect x="16" y="16" width="{FW-29}" height="168" fill="{t["panel"]}"/>
    <!-- Halftone corner wash -->
    <polygon points="330,16 {FW-13},16 {FW-13},184 280,184" fill="url(#ctone)" opacity=".14"/>
    <!-- Subtle flowing Astral Tide wave inside panel -->
    <g transform="translate(0,152)" opacity=".20"><path class="wave" d="{wave_p}" fill="{a}"/></g>
    <!-- Rotating dashed orbit ring around illustration -->
    <g transform="translate(467,114)">
      <g class="orbRing">
        <circle r="66" fill="none" stroke="{b}" stroke-width="1.3" stroke-dasharray="10 8" opacity=".45"/>
      </g>
    </g>
  </g>
  <rect x="16" y="16" width="{FW-29}" height="168" rx="14" fill="none" stroke="{t["hair_soft"]}" stroke-width="1.4"/>

  <!-- Big manga issue number -->
  <text x="34" y="164" font-family="M300" font-size="92" letter-spacing="-4" fill="{t["text"]}" opacity=".88">{p["n"]}</text>

  <!-- Tape/issue chip -->
  <rect x="34" y="34" width="{text_w('PROJECT / ' + p['n'], 11, 700, 2)+24}" height="26" rx="13" fill="{t["card"]}" stroke="{t["hair_soft"]}" stroke-width="1.4"/>
  <text x="46" y="51.5" font-family="M700" font-size="11" letter-spacing="2" fill="{t["muted"]}">PROJECT / {p["n"]}</text>

  <!-- Custom animated app illustration (static base transform so delay never jumps) -->
  <g transform="translate(414,62) scale(1.06)">
    <g class="ill">{ill(p["key"], a, b, t["panel"], t["muted"])}</g>
  </g>

  <!-- Status pill -->
  <g transform="translate({FW-30-pill_w},34)">
    <rect width="{pill_w}" height="26" rx="13" fill="{t["card"]}" stroke="{t["hair_soft"]}" stroke-width="1.4"/>
    {f'<circle class="pulse" cx="15" cy="13" r="4" fill="{dot}"/>' if st in ("active", "dev") else ""}
    <circle cx="15" cy="13" r="4" fill="{dot}"/>
    <text x="27" y="17.5" font-family="M700" font-size="12" letter-spacing="2.2" fill="{t["text"] if st!='archived' else t['muted']}">{label}</text>
  </g>

  <!-- Title + brush wipe + mini OVA equalizer -->
  <g class="draw">{brush(28, 234, title_w+14, 10, a, opacity=.88)}</g>
  <text x="32" y="229" font-family="M800" font-size="32" letter-spacing="-0.5" fill="{t["text"]}">{esc(p["name"])}</text>
  {eq_mini}
  <text x="32" y="260" font-family="M700" font-size="12" letter-spacing="2.4" fill="{a}">{esc(p["meta"])}</text>
  {desc}

  <!-- Cartridge bottom progress/meter track -->
  <rect x="32" y="332" width="{FW-64}" height="4" rx="2" fill="{t["hair_soft"]}" opacity=".55"/>
  <rect class="meter" x="32" y="332" width="{FW-64}" height="4" rx="2" fill="{a}" opacity="{ '0.85' if st != 'archived' else '0.35' }"/>

  <!-- CTA + ANDROID tag -->
  <text x="32" y="{FH-18}" font-family="M700" font-size="15" fill="{cta_col}">{esc(cta)}</text>
  <g transform="translate({FW-32-android_w},{FH-35})">
    <rect width="{android_w}" height="24" rx="12" fill="{a}" fill-opacity=".16" stroke="{a}" stroke-opacity=".35" stroke-width="1"/>
    <text x="11" y="16" font-family="M700" font-size="11" letter-spacing="1.6" fill="{a}">ANDROID</text>
  </g>
</g>

<!-- Outer comic border + counter-orbiting glowing borders -->
<rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["hair"]}" stroke-width="{t["stroke_w"]}"/>
{"" if st == "archived" else f'<rect class="btrace" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{a}" stroke-width="2.6" stroke-linecap="round"/><rect class="btrace2" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{b}" stroke-width="2.2" stroke-linecap="round"/>'}
</svg>'''
    save(f"card-{p['key']}-{theme}.svg", svg)


# =====================================================================
# FOOTER (Astral Tide Waves + OVA Spinning Reel + Neo-Manga Stamp)
# =====================================================================
def footer(theme):
    t = THEMES[theme]
    W, H = 1200, 176
    FW, FH = W - 8, H - 8
    line = "Calm. Sharp. Anime."
    lw = text_w(line, 24, 800, 0)
    cx = FW / 2
    wave_a = (
        "M0,28 Q75,6 150,28 T300,28 T450,28 T600,28 T750,28 T900,28 T1050,28 T1200,28 T1350,28 T1500,28 V90 H0 Z"
    )
    wave_b = (
        "M0,34 Q75,14 150,34 T300,34 T450,34 T600,34 T750,34 T900,34 T1050,34 T1200,34 T1350,34 T1500,34 V90 H0 Z"
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{line}">
<style>{font_css((400,700,800))}
.tw{{animation:tw 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.7)}}50%{{opacity:1;transform:scale(1.1)}}}}
.draw{{animation:draw 1.4s cubic-bezier(.6,0,.2,1) .2s both}}
@keyframes draw{{from{{clip-path:inset(0 50% 0 50%)}}to{{clip-path:inset(0 0 0 0)}}}}
.reel{{animation:spin 5.5s linear infinite;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.waveA{{animation:wave 8s linear infinite}}
.waveB{{animation:wave 11.5s linear infinite reverse}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-300px)}}}}
.blink{{animation:blink 1.6s steps(1) infinite}}
@keyframes blink{{0%,54%{{opacity:1}}55%,100%{{opacity:.2}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.draw{{clip-path:none !important}}}}
</style>
<defs>
  <clipPath id="fclip"><rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20"/></clipPath>
</defs>
<rect x="6.5" y="6.5" width="{FW}" height="{FH}" rx="20" fill="{t["shadow"]}" opacity="{ '0.24' if theme=='dark' else '0.88' }"/>
<g clip-path="url(#fclip)">
  <rect x="1.5" y="1.5" width="{FW}" height="{FH}" fill="{t["bg"]}"/>
  <g transform="translate(0,122)" opacity=".18"><path class="waveB" d="{wave_b}" fill="{t["violet"]}"/></g>
  <g transform="translate(0,132)" opacity=".26"><path class="waveA" d="{wave_a}" fill="{t["mint"]}"/></g>

  <line x1="52" y1="44" x2="{cx-68}" y2="44" stroke="{t["hair_soft"]}" stroke-width="1.8"/>
  <line x1="{cx+68}" y1="44" x2="{FW-52}" y2="44" stroke="{t["hair_soft"]}" stroke-width="1.8"/>

  {cassette_reel(cx-34, 44, 14, t["mint"])}
  {crescent(cx, 44, 13, t["violet"])}
  {cassette_reel(cx+34, 44, 14, t["pink"])}
  {sparkle(cx+56, 28, 6, t["amber"], "tw")}
  {sparkle(cx-56, 28, 5, t["mint"], "tw", 1.2)}

  <g class="draw">{brush(cx-lw/2-12, 95, lw+24, 11, t["mint"], opacity=.88)}</g>
  <text x="{cx}" y="89" text-anchor="middle" font-family="M800" font-size="24" fill="{t["text"]}">{line}</text>
  <text x="{cx}" y="124" text-anchor="middle" font-family="M700" font-size="12" letter-spacing="4" fill="{t["muted"] if theme=='dark' else t['text']}">ZYKRAVE — THANKS FOR STOPPING BY</text>

  <!-- Mini END tape stamp -->
  <circle class="blink" cx="{FW-94}" cy="138" r="4" fill="{t["pink"]}"/>
  <text x="{FW-84}" y="142" font-family="M700" font-size="11" letter-spacing="1.8" fill="{t["text"] if theme=='light' else t['muted']}">END</text>
</g>
<rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["hair"]}" stroke-width="{t["stroke_w"]}"/>
</svg>'''
    save(f"footer-{theme}.svg", svg)


# =====================================================================
# ACHIEVEMENTS SHOWCASE (real GitHub achievements + embedded WebP badges)
# =====================================================================
ACHIEVEMENTS = [
    ("galaxy-brain", "Galaxy Brain", "Accepted answers"),
    ("pull-shark", "Pull Shark", "Merged pull requests"),
    ("quickdraw", "Quickdraw", "Fast issue / PR close"),
    ("starstruck", "Starstruck", "Starred repository"),
    ("yolo", "YOLO", "Merged without review"),
]


def achievements(theme):
    t = THEMES[theme]
    W, H = 1200, 278
    FW, FH = W - 10, H - 10
    wave_p = "M0,26 Q75,6 150,26 T300,26 T450,26 T600,26 T750,26 T900,26 T1050,26 T1200,26 T1350,26 T1500,26 V80 H0 Z"
    slots = []
    centers = [122, 358, 595, 832, 1068]
    ring_colors = [t["mint"], t["violet"], t["pink"], t["coral"], t["amber"]]
    for i, ((slug, label, sub), cx) in enumerate(zip(ACHIEVEMENTS, centers)):
        rc = ring_colors[i % len(ring_colors)]
        d_off = round(i * 0.45, 2)
        b64 = MEDIA_WEBP_B64[slug]
        slots.append(
            f'<g transform="translate({cx},112)">'
            f'<circle r="60" fill="{t["panel"]}" stroke="{t["hair_soft"]}" stroke-width="1.5"/>'
            f'<g class="orbRing" style="animation-duration:{16+i*2}s">'
            f'<circle r="69" fill="none" stroke="{rc}" stroke-width="1.6" stroke-dasharray="14 8 4 8" opacity=".68"/>'
            f'</g>'
            f'<g class="bob" style="animation-delay:{d_off}s">'
            f'<image href="data:image/webp;base64,{b64}" x="-48" y="-48" width="96" height="96"/>'
            f'</g>'
            + sparkle(50, -48, 7, rc, "tw", d_off)
            + f'</g>'
            f'<text x="{cx}" y="214" text-anchor="middle" font-family="M800" font-size="18" letter-spacing="-0.2" fill="{t["text"]}">{esc(label)}</text>'
            f'<text x="{cx}" y="236" text-anchor="middle" font-family="M400" font-size="13" fill="{t["muted"]}">{esc(sub)}</text>'
        )

    dividers = "".join(
        f'<line x1="{x}" y1="54" x2="{x}" y2="{FH-56}" stroke="{t["hair_soft"]}" stroke-width="1.2" opacity=".7"/>'
        for x in (240, 476, 714, 950)
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Zykrave GitHub Achievements: Galaxy Brain, Pull Shark, Quickdraw, Starstruck, YOLO">
<style>{font_css((400,700,800))}
.bob{{animation:bob 4.8s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
.orbRing{{animation:spin 18s linear infinite;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.tw{{animation:tw 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.7)}}50%{{opacity:1;transform:scale(1.1)}}}}
.shine{{animation:shine 5.8s ease-in-out infinite}}
@keyframes shine{{0%{{transform:translateX(-220px);opacity:0}}28%{{opacity:.14}}55%{{opacity:0}}100%{{transform:translateX(1450px);opacity:0}}}}
.wave{{animation:wave 9s linear infinite}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-300px)}}}}
.btrace{{stroke-dasharray:260 2640;animation:btrace 7s linear infinite}}
.btrace2{{stroke-dasharray:180 2720;animation:btrace 7s linear infinite reverse}}
@keyframes btrace{{to{{stroke-dashoffset:-2900}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}}}
</style>
<defs>
  <pattern id="atone" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.25" fill="{t["tone"]}"/></pattern>
  <clipPath id="aclip"><rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20"/></clipPath>
</defs>
<rect x="8" y="8" width="{FW}" height="{FH}" rx="20" fill="{t["shadow"]}" opacity="{t["shadow_op"]}"/>
<g clip-path="url(#aclip)">
  <rect x="1.5" y="1.5" width="{FW}" height="{FH}" fill="{t["card"]}"/>
  <rect width="{FW}" height="{FH}" fill="url(#atone)" opacity=".06"/>
  <rect class="shine" x="0" y="0" width="140" height="{H}" fill="{t["mint"]}" opacity=".12" transform="skewX(-22)"/>
  <g transform="translate(0,224)" opacity=".14"><path class="wave" d="{wave_p}" fill="{t["mint"]}"/></g>
  {dividers}
  {"".join(slots)}
</g>
<rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["hair"]}" stroke-width="{t["stroke_w"]}"/>
<rect class="btrace" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["mint"]}" stroke-width="2.8" stroke-linecap="round"/>
<rect class="btrace2" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["pink"]}" stroke-width="2.2" stroke-linecap="round"/>
</svg>'''
    save(f"achievements-{theme}.svg", svg)


# =====================================================================
# CONTRIBUTOR SPOTLIGHT CARD (Mohammad Bayzed · @mbtfelix)
# =====================================================================
def contributor_card(theme):
    t = THEMES[theme]
    W, H = 1200, 248
    FW, FH = W - 10, H - 10
    wave_p = "M0,26 Q75,6 150,26 T300,26 T450,26 T600,26 T750,26 T900,26 T1050,26 T1200,26 T1350,26 T1500,26 V80 H0 Z"
    name = "Mohammad Bayzed"
    nw = text_w(name, 34, 800, -0.5)
    b64 = MEDIA_WEBP_B64["mbtfelix"]
    chip1_w = text_w("TSUBAKY-MEDIA · 13 PRs", 11.5, 700, 1.4) + 26
    chip2_w = text_w("FIXTB · 2 PRs", 11.5, 700, 1.4) + 26

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Contributor: Mohammad Bayzed (@mbtfelix) — 15 merged PRs across Tsubaky-Media and FixTB">
<style>{font_css((300,400,700,800))}
.pulse{{animation:pulse 1.9s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pulse{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
.ringSpin{{animation:spin 6s linear infinite;transform-box:fill-box;transform-origin:center}}
.ringRev{{animation:spin 12s linear infinite reverse;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.tw{{animation:tw 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.7)}}50%{{opacity:1;transform:scale(1.1)}}}}
.draw{{animation:draw 1.0s cubic-bezier(.6,0,.2,1) both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.shine{{animation:shine 5.6s ease-in-out infinite}}
@keyframes shine{{0%{{transform:translateX(-220px);opacity:0}}28%{{opacity:.14}}55%{{opacity:0}}100%{{transform:translateX(1450px);opacity:0}}}}
.wave{{animation:wave 8.5s linear infinite}}
@keyframes wave{{from{{transform:translateX(0)}}to{{transform:translateX(-300px)}}}}
.eqm{{animation:eqm 1s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center bottom}}
@keyframes eqm{{0%{{transform:scaleY(.28)}}55%{{transform:scaleY(1)}}100%{{transform:scaleY(.48)}}}}
.btrace{{stroke-dasharray:240 2580;animation:btrace 6.5s linear infinite}}
.btrace2{{stroke-dasharray:170 2650;animation:btrace 6.5s linear infinite reverse}}
@keyframes btrace{{to{{stroke-dashoffset:-2820}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.draw{{clip-path:none !important}}}}
</style>
<defs>
  <pattern id="ctone2" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.25" fill="{t["tone"]}"/></pattern>
  <linearGradient id="avatarRing" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t["mint"]}"/>
    <stop offset="50%" stop-color="{t["pink"]}"/>
    <stop offset="100%" stop-color="{t["violet"]}"/>
  </linearGradient>
  <clipPath id="cclip"><rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20"/></clipPath>
  <clipPath id="avClip"><circle cx="128" cy="119" r="56"/></clipPath>
</defs>

<rect x="8" y="8" width="{FW}" height="{FH}" rx="20" fill="{t["shadow"]}" opacity="{t["shadow_op"]}"/>
<g clip-path="url(#cclip)">
  <rect x="1.5" y="1.5" width="{FW}" height="{FH}" fill="{t["card"]}"/>
  <!-- Right halftone accent panel -->
  <polygon points="885,0 {FW},0 {FW},{FH} 835,{FH}" fill="{t["surface"]}" opacity=".68"/>
  <polygon points="885,0 {FW},0 {FW},{FH} 835,{FH}" fill="url(#ctone2)" opacity=".12"/>
  <line x1="885" y1="0" x2="835" y2="{FH}" stroke="{t["mint"]}" stroke-width="1.8" opacity=".5"/>
  <!-- Shimmer & wave -->
  <rect class="shine" x="0" y="0" width="130" height="{H}" fill="{t["mint"]}" opacity=".14" transform="skewX(-22)"/>
  <g transform="translate(0,196)" opacity=".16"><path class="wave" d="{wave_p}" fill="{t["mint"]}"/></g>

  <!-- Avatar with animated neon-blue/OmniUI spinning ring (nod to his Tsubaky-Media PR!) -->
  <g transform="translate(128,119)">
    <circle class="pulse" r="62" fill="none" stroke="{t["mint"]}" stroke-width="2"/>
    <g class="ringRev"><circle r="72" fill="none" stroke="{t["violet"]}" stroke-width="1.5" stroke-dasharray="10 8" opacity=".58"/></g>
    <g class="ringSpin"><circle r="63" fill="none" stroke="url(#avatarRing)" stroke-width="4.5" stroke-dasharray="135 52" stroke-linecap="round"/></g>
  </g>
  <circle cx="128" cy="119" r="57" fill="{t["panel"]}"/>
  <image href="data:image/webp;base64,{b64}" x="72" y="63" width="112" height="112" clip-path="url(#avClip)" preserveAspectRatio="xMidYMid slice"/>
  {sparkle(182, 66, 8, t["pink"], "tw", 0.3)}

  <!-- Identity block -->
  <g transform="translate(236,36)">
    <rect width="144" height="25" rx="12.5" fill="{t["panel"]}" stroke="{t["hair_soft"]}" stroke-width="1.3"/>
    <circle class="pulse" cx="15" cy="12.5" r="3.8" fill="{t["mint"]}"/>
    <circle cx="15" cy="12.5" r="3.8" fill="{t["mint"]}"/>
    <text x="27" y="16.8" font-family="M700" font-size="11" letter-spacing="2" fill="{t["text"]}">CONTRIBUTOR</text>
    <text x="160" y="16.8" font-family="M700" font-size="11" letter-spacing="2.2" fill="{t["muted"]}">FRIEND &amp; CO-BUILDER</text>
  </g>

  <g class="draw">{brush(232, 114, nw+16, 11, t["mint"], opacity=.88)}</g>
  <text x="236" y="109" font-family="M800" font-size="34" letter-spacing="-0.5" fill="{t["text"]}">{esc(name)}</text>
  <text x="{236+nw+16}" y="106" font-family="M700" font-size="17" fill="{t["mint"]}">@mbtfelix</text>
  <text x="236" y="144" font-family="M400" font-size="16" fill="{t["muted"]}">EEE Student at NITER (University of Dhaka)</text>

  <!-- Project contribution chips -->
  <g transform="translate(236,168)">
    <rect width="{chip1_w}" height="28" rx="14" fill="{t["mint"]}" fill-opacity=".14" stroke="{t["mint"]}" stroke-opacity=".4" stroke-width="1.2"/>
    <text x="13" y="18.5" font-family="M700" font-size="11.5" letter-spacing="1.4" fill="{t["mint"]}">TSUBAKY-MEDIA · 13 PRs</text>
  </g>
  <g transform="translate({236+chip1_w+12},168)">
    <rect width="{chip2_w}" height="28" rx="14" fill="{t["violet"]}" fill-opacity=".14" stroke="{t["violet"]}" stroke-opacity=".4" stroke-width="1.2"/>
    <text x="13" y="18.5" font-family="M700" font-size="11.5" letter-spacing="1.4" fill="{t["violet"]}">FIXTB · 2 PRs</text>
  </g>

  <!-- Right stats block -->
  <text x="916" y="106" font-family="M300" font-size="70" letter-spacing="-2" fill="{t["text"]}">15</text>
  <text x="920" y="132" font-family="M700" font-size="12" letter-spacing="2.4" fill="{t["mint"]}">MERGED PRS</text>
  <text x="920" y="152" font-family="M400" font-size="13" fill="{t["muted"]}">23 commits · 2 repos</text>

  <!-- Equalizer + CTA -->
  <g opacity=".88">
    <rect class="eqm" style="animation-delay:0s" x="1116" y="66" width="7" height="22" rx="2" fill="{t["mint"]}"/>
    <rect class="eqm" style="animation-delay:.25s" x="1126" y="58" width="7" height="30" rx="2" fill="{t["pink"]}"/>
    <rect class="eqm" style="animation-delay:.45s" x="1136" y="70" width="7" height="18" rx="2" fill="{t["violet"]}"/>
  </g>
  <text x="920" y="196" font-family="M700" font-size="15" fill="{t["mint"]}">View profile  →</text>
</g>
<rect x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["hair"]}" stroke-width="{t["stroke_w"]}"/>
<rect class="btrace" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["mint"]}" stroke-width="2.8" stroke-linecap="round"/>
<rect class="btrace2" x="1.5" y="1.5" width="{FW}" height="{FH}" rx="20" fill="none" stroke="{t["pink"]}" stroke-width="2.2" stroke-linecap="round"/>
</svg>'''
    save(f"contributor-mbtfelix-{theme}.svg", svg)


if __name__ == "__main__":
    for th in THEMES:
        hero(th)
        footer(th)
        achievements(th)
        contributor_card(th)
        for k, n, ti, ac in SECTIONS:
            header(th, k, n, ti, ac)
        for idx, p in enumerate(PROJECTS):
            card(th, p, idx)
    print("done", len(os.listdir(OUT)), "files")
