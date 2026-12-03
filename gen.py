#!/usr/bin/env python3
"""Generate Cream Ink SVG assets (light + dark) for the Zykrave GitHub profile README."""
import base64, io, os
from fonts_data import FONT_B64, METRICS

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
        for w in weights)

# ---------- Cream Ink tokens ----------
THEMES = {
    "light": dict(bg="#F2EBDD", surface="#F9F4EA", card="#FBF8F1", panel="#F2EBDD", text="#1A1714",
                  muted="#6E665B", hair="#DDD3C2", accent="#2B47E8", spark="#E5383B", tone="#1A1714"),
    "dark": dict(bg="#171512", surface="#1F1C18", card="#26221D", panel="#1F1C18", text="#F2EBDD",
                 muted="#A39A8B", hair="#34302A", accent="#7B91FF", spark="#E5383B", tone="#F2EBDD"),
}
ACCENTS = {  # per-app accent (light, dark)
    "blue": ("#2B47E8", "#7B91FF"), "teal": ("#0E9F8E", "#4FD1C0"),
    "indigo": ("#5B3DF5", "#9C8BFF"), "red": ("#D1243B", "#FF7A8A"), "ink": ("#6E665B", "#A39A8B"),
}

def brush(x, y, w, h, color, cls="", opacity=1):
    """Hand-painted tapered ink stroke (filled path), scaled into a w×h box."""
    sx, sy = w / 200, h / 12
    pts = ("M2,7.2 C18,3.6 46,2.2 82,2.4 C122,2.6 162,2.9 191,4.6 C199,5.1 200,7.6 193,8.4 "
           "C160,10.2 118,9.6 84,10.1 C52,10.6 24,11.3 7,10.4 C0,10 -1,8 2,7.2 Z")
    return (f'<g class="{cls}" transform="translate({x:.1f},{y:.1f}) scale({sx:.4f},{sy:.4f})">'
            f'<path d="{pts}" fill="{color}" opacity="{opacity}"/></g>')

def sparkle(x, y, r, color, cls="", delay=0):
    d = (f"M{x},{y-r} C{x+r*0.12},{y-r*0.12} {x+r*0.12},{y-r*0.12} {x+r},{y} "
         f"C{x+r*0.12},{y+r*0.12} {x+r*0.12},{y+r*0.12} {x},{y+r} "
         f"C{x-r*0.12},{y+r*0.12} {x-r*0.12},{y+r*0.12} {x-r},{y} "
         f"C{x-r*0.12},{y-r*0.12} {x-r*0.12},{y-r*0.12} {x},{y-r} Z")
    return f'<path class="{cls}" style="animation-delay:{delay}s;transform-origin:{x}px {y}px" d="{d}" fill="{color}"/>'

def crescent(cx, cy, R, color, extra=""):
    return (f'<path {extra} d="M{cx},{cy-R} A{R},{R} 0 1 0 {cx},{cy+R} A{R*1.25:.1f},{R*1.25:.1f} 0 0 1 {cx},{cy-R} Z" fill="{color}"/>')

def bolt(x, y, s, color):
    return (f'<path transform="translate({x},{y}) scale({s})" '
            f'd="M13,0 L2,16 L10,16 L6,30 L20,11 L12,11 L16,0 Z" fill="{color}"/>')

def save(name, svg):
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# =====================================================================
# HERO
# =====================================================================
def hero(theme):
    t = THEMES[theme]; W, H = 1200, 380
    name_size = 132
    name_w = text_w("Zykrave", name_size, 800, -3)
    nx, ny = 96, 222
    roles = ["Self-taught developer", "Open-source Android apps", "Calm. Sharp. Anime."]
    # skyline (hairline) along bottom right
    sky, x = [], 640
    import random; random.seed(7)
    heights = [46, 70, 38, 92, 58, 110, 64, 84, 40, 76, 52, 98, 60, 44]
    windows = []
    for i, h in enumerate(heights):
        bw = random.choice([30, 38, 44])
        sky.append(f'<rect x="{x}" y="{H-24-h}" width="{bw}" height="{h}" rx="3"/>')
        for wy in range(H - 24 - h + 12, H - 34, 16):
            for wx in range(x + 8, x + bw - 8, 12):
                if random.random() < 0.18:
                    d = round(random.uniform(0, 6), 1)
                    windows.append(f'<rect class="win" style="animation-delay:{d}s" x="{wx}" y="{wy}" width="4" height="6" rx="1"/>')
        x += bw + 6
        if x > W - 60: break
    role_txt = "".join(
        f'<text class="role r{i}" x="{nx+4}" y="{ny+82}" font-family="M700" font-size="28" fill="{t["accent"]}">{esc(r)}</text>'
        for i, r in enumerate(roles))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Zykrave — Quiet souls see the loudest stories">
<style>{font_css((300,400,700,800))}
.up{{opacity:0;animation:up .9s cubic-bezier(.2,.8,.2,1) .15s forwards}}
.up2{{opacity:0;animation:up .9s cubic-bezier(.2,.8,.2,1) .45s forwards}}
.up3{{opacity:0;animation:up .9s cubic-bezier(.2,.8,.2,1) 1.1s forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.draw{{animation:draw 1.1s cubic-bezier(.6,0,.2,1) .7s both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.role{{opacity:0;animation:role 9s infinite}}
.r1{{animation-delay:3s}} .r2{{animation-delay:6s}}
@keyframes role{{0%{{opacity:0;transform:translateY(8px)}}5%,30%{{opacity:1;transform:none}}36%,100%{{opacity:0;transform:translateY(-8px)}}}}
.tw{{animation:tw 3.2s ease-in-out infinite;transform-box:fill-box}}
@keyframes tw{{0%,100%{{opacity:.25;transform:scale(.7)}}50%{{opacity:1;transform:scale(1)}}}}
.moon{{animation:float 7s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
.win{{fill:{t["accent"]};opacity:.15;animation:win 6s steps(1) infinite}}
@keyframes win{{0%,60%{{opacity:.15}}61%,100%{{opacity:.75}}}}
.zap{{animation:zap 4s ease-in-out 1.6s infinite;transform-box:fill-box;transform-origin:center}}
@keyframes zap{{0%,90%,100%{{transform:none}}93%{{transform:rotate(-12deg) scale(1.15)}}96%{{transform:rotate(8deg)}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.up,.up2,.up3,.r0{{opacity:1 !important}}.r1,.r2{{opacity:0 !important}}.draw{{clip-path:none !important}}}}
</style>
<defs>
  <pattern id="tone" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{t["tone"]}"/></pattern>
  <radialGradient id="fade" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="toneMask"><circle cx="985" cy="150" r="260" fill="url(#fade)"/></mask>
  <mask id="crescent"><rect width="{W}" height="{H}" fill="#fff"/><circle cx="1020" cy="128" r="58" fill="#000"/></mask>
  <clipPath id="frame"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{t["bg"]}"/>
  <rect width="{W}" height="{H}" fill="url(#tone)" opacity=".10" mask="url(#toneMask)"/>
  <g class="moon">
    <circle cx="990" cy="150" r="62" fill="{t["accent"]}" mask="url(#crescent)"/>
    <circle cx="990" cy="150" r="88" fill="none" stroke="{t["accent"]}" stroke-width="1.5" opacity=".25"/>
  </g>
  <g fill="{t["surface"]}" stroke="{t["hair"]}" stroke-width="1.5">{"".join(sky)}</g>
  <g>{"".join(windows)}</g>
  <line x1="0" y1="{H-24}" x2="{W}" y2="{H-24}" stroke="{t["hair"]}" stroke-width="1.5"/>
  {sparkle(860, 70, 9, t["accent"], "tw", 0)}{sparkle(1110, 250, 7, t["accent"], "tw", 1.1)}
  {sparkle(1140, 70, 5, t["muted"], "tw", 2.0)}{sparkle(800, 170, 5, t["muted"], "tw", .6)}
  <text x="44" y="{H/2}" transform="rotate(-90 44 {H/2})" text-anchor="middle" font-family="M700" font-size="12" letter-spacing="4" fill="{t["muted"]}">EPISODE 01 — ZYKRAVE</text>
  <line x1="64" y1="60" x2="64" y2="{H-60}" stroke="{t["hair"]}" stroke-width="1.5"/>
  <g class="up"><text x="{nx+4}" y="{ny-118}" font-family="M700" font-size="15" letter-spacing="5" fill="{t["muted"]}">HELLO, WORLD — I'M</text></g>
  <g class="draw">{brush(nx-6, ny+18, name_w+24, 14, t["accent"])}</g>
  <g class="up2"><text x="{nx}" y="{ny}" font-family="M800" font-size="{name_size}" letter-spacing="-3" fill="{t["text"]}">Zykrave</text></g>
  <g class="up2"><g class="zap">{bolt(nx+name_w+18, ny-96, 1.55, t["spark"])}</g></g>
  {role_txt}
  <g class="up3"><text x="{nx+4}" y="{ny+124}" font-family="M400" font-size="18" fill="{t["muted"]}">“Quiet souls see the loudest stories.”</text></g>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28" fill="none" stroke="{t["hair"]}" stroke-width="2"/>
</svg>'''
    save(f"hero-{theme}.svg", svg)

# =====================================================================
# SECTION HEADERS
# =====================================================================
SECTIONS = [("about", "01", "About Me"), ("projects", "02", "Projects"), ("stack", "03", "Tech Stack"),
            ("stats", "04", "GitHub Stats"), ("support", "05", "Support My Work")]

def header(theme, key, num, title):
    t = THEMES[theme]; W, H = 1200, 104
    nw = text_w(num, 52, 300, -1)
    tx = 24 + nw + 22
    tw = text_w(title, 36, 800, -0.5)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">
<style>{font_css((300,700,800))}
.draw{{animation:draw 1s cubic-bezier(.6,0,.2,1) .2s both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.tw{{animation:tw 3s ease-in-out infinite;transform-box:fill-box}}
@keyframes tw{{0%,100%{{opacity:.35;transform:scale(.75)}}50%{{opacity:1;transform:scale(1)}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.draw{{clip-path:none !important}}}}
</style>
<text x="24" y="66" font-family="M300" font-size="52" letter-spacing="-1" fill="{t["muted"]}">{num}</text>
<g class="draw">{brush(tx-4, 70, tw+14, 13, t["accent"])}</g>
<text x="{tx}" y="64" font-family="M800" font-size="36" letter-spacing="-0.5" fill="{t["text"]}">{esc(title)}</text>
{sparkle(tx+tw+22, 34, 8, t["accent"], "tw")}
<line x1="{tx+tw+48}" y1="52" x2="{W-24}" y2="52" stroke="{t["hair"]}" stroke-width="1.5"/>
</svg>'''
    save(f"h-{key}-{theme}.svg", svg)

# =====================================================================
# PROJECT CARDS
# =====================================================================
def ill(kind, a, card, muted):
    s = f'fill="none" stroke="{a}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    soft = f'fill="{a}" fill-opacity=".18"'
    if kind == "anirumy":  # screen + play + gallery tiles + sparkle
        return (f'<rect x="8" y="20" width="70" height="50" rx="9" {soft}/><rect x="8" y="20" width="70" height="50" rx="9" {s}/>'
                f'<path d="M37,35 L52,45 L37,55 Z" fill="{a}"/><path d="M30,82 H56" {s}/>'
                f'<rect x="70" y="52" width="24" height="30" rx="5" fill="{card}"/><rect x="70" y="52" width="24" height="30" rx="5" {s}/>'
                f'<path d="M74,76 L80,68 L84,72 L90,64" {s}/>'
                f'<path class="tw" d="M88,8 C89,15 89,15 96,16 C89,17 89,17 88,24 C87,17 87,17 80,16 C87,15 87,15 88,8Z" fill="{a}"/>')
    if kind == "toolix":  # app grid
        return (f'<rect x="12" y="12" width="34" height="34" rx="10" {soft}/><rect x="12" y="12" width="34" height="34" rx="10" {s}/>'
                f'<rect x="54" y="12" width="34" height="34" rx="10" {s}/><rect x="12" y="54" width="34" height="34" rx="10" {s}/>'
                f'<rect x="54" y="54" width="34" height="34" rx="10" {s}/>'
                f'<path d="M22,29 H36 M29,22 V36" {s}/><circle cx="71" cy="29" r="7" {s}/>'
                f'<path d="M22,71 L36,71 M22,64 L32,64 M22,78 L30,78" {s}/><path d="M64,78 L71,62 L78,78" {s}/>')
    if kind == "nekoumy":  # open book with cat ears
        return (f'<path d="M50,34 C38,26 22,25 10,29 V80 C22,76 38,77 50,84 C62,77 78,76 90,80 V29 C78,25 62,26 50,34 Z" {soft}/>'
                f'<path d="M50,34 C38,26 22,25 10,29 V80 C22,76 38,77 50,84 C62,77 78,76 90,80 V29 C78,25 62,26 50,34 Z" {s}/>'
                f'<path d="M50,34 V84" {s}/><path d="M38,27 L42,13 L50,24 L58,13 L62,27" {s}/>'
                f'<path d="M20,44 C28,42 34,42 40,45 M20,56 C28,54 34,54 40,57 M60,45 C66,42 72,42 80,44 M60,57 C66,54 72,54 80,56" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/>')
    if kind == "yorune":  # music note + crescent
        return (f'<circle cx="30" cy="74" r="11" {soft}/><circle cx="30" cy="74" r="11" {s}/><circle cx="68" cy="66" r="11" {s}/>'
                f'<path d="M41,74 V26 L79,18 V66" {s}/><path d="M41,38 L79,30" {s}/>'
                + crescent(88, 20, 11, a))
    if kind == "qelun":  # photo frame with moon + hills
        return (f'<rect x="10" y="16" width="80" height="66" rx="10" {soft}/><rect x="10" y="16" width="80" height="66" rx="10" {s}/>'
                f'<path d="M10,70 L34,48 L50,62 L62,52 L90,74" {s}/>'
                + crescent(70, 36, 10, a) +
                f'<rect x="22" y="88" width="56" height="4" rx="2" fill="{a}" opacity=".5"/>')
    if kind == "wifumi":  # wifi arcs + gauge tick
        return (f'<path d="M14,44 A52,52 0 0 1 86,44" {s}/><path d="M26,56 A36,36 0 0 1 74,56" {s}/>'
                f'<path d="M38,68 A19,19 0 0 1 62,68" {s}/><circle cx="50" cy="80" r="6" fill="{a}"/>'
                f'<circle cx="50" cy="80" r="16" {soft}/>')
    if kind == "kakushi":  # keyboard + lock
        return (f'<rect x="8" y="46" width="84" height="42" rx="9" {soft}/><rect x="8" y="46" width="84" height="42" rx="9" {s}/>'
                + "".join(f'<rect x="{x}" y="{y}" width="8" height="7" rx="2" fill="{a}" opacity=".7"/>'
                          for y in (56, 68) for x in (18, 30, 42, 54, 66, 78) if not (y == 68 and x in (30, 42, 54, 66)))
                + f'<rect x="30" y="68" width="44" height="7" rx="2" fill="{a}" opacity=".7"/>'
                f'<path d="M42,30 V22 A8,8 0 0 1 58,22 V30" {s}/><rect x="36" y="28" width="28" height="20" rx="5" fill="{card}"/>'
                f'<rect x="36" y="28" width="28" height="20" rx="5" {s}/><circle cx="50" cy="38" r="2.6" fill="{a}"/>')
    if kind == "kuro":  # archive box
        return (f'<rect x="10" y="22" width="80" height="18" rx="5" {soft}/><rect x="10" y="22" width="80" height="18" rx="5" {s}/>'
                f'<path d="M16,40 V76 A6,6 0 0 0 22,82 H78 A6,6 0 0 0 84,76 V40" {s}/><path d="M40,54 H60" {s}/>')
    return ""

PROJECTS = [
    dict(key="anirumy", n="01", name="Anirumy", meta="KOTLIN · ANDROID · ANILIST", accent="blue", status="active",
         desc=["Android AniList client — a fork of AniHyou", "with a brand-new Gallery tab."]),
    dict(key="toolix", n="02", name="ToolixHub", meta="ANDROID · OFFLINE · UTILITIES", accent="teal", status="active",
         desc=["All-in-one offline multitool for Android.", "Many handy tools, zero internet needed."]),
    dict(key="nekoumy", n="03", name="Nekoumy", meta="ANDROID · READER", accent="indigo", status="dev",
         desc=["A calm, focused book reader for Android.", "Built for long reading sessions."]),
    dict(key="yorune", n="04", name="Yorune", meta="ANDROID · MEDIA PLAYER", accent="red", status="dev",
         desc=["Music and video player for Android", "with a quiet, night-time feel."]),
    dict(key="qelun", n="05", name="Qelun-Gallery", meta="ANDROID · PHOTOS · VIDEOS", accent="blue", status="dev",
         desc=["Photo and video gallery for Android", "with a quiet, lunar atmosphere."]),
    dict(key="wifumi", n="06", name="WIFUMI", meta="ANDROID · NETWORK TOOLS", accent="teal", status="dev",
         desc=["Speed test, Wi-Fi analyzer and", "network tools in one app."]),
    dict(key="kakushi", n="07", name="Kakushi-Keyboard", meta="ANDROID · KEYBOARD", accent="indigo", status="planned",
         desc=["A privacy-focused keyboard for Android.", "What you type stays on your device."]),
    dict(key="kuro", n="08", name="Kuro", meta="ANDROID · ANIYOMI FORK", accent="ink", status="archived",
         desc=["Anime and manga app based on Aniyomi.", "No longer maintained."]),
]
STATUS = {"active": "ACTIVE", "dev": "IN DEVELOPMENT", "planned": "PLANNED", "archived": "ARCHIVED"}

def card(theme, p):
    t = THEMES[theme]; W, H = 600, 384
    a = ACCENTS[p["accent"]][0 if theme == "light" else 1]
    st = p["status"]
    dot = t["spark"] if st == "active" else (a if st == "dev" else t["muted"])
    label = STATUS[st]
    lw = text_w(label, 12, 700, 2.4)
    pill_w = lw + 40
    title_w = text_w(p["name"], 32, 800, -0.5)
    cta = "View repository  →" if p.get("repo") else ("Archived  ·  source on GitHub" if st == "archived" else "Coming soon")
    cta_col = a if p.get("repo") else t["muted"]
    desc = "".join(f'<text x="32" y="{290 + i*25}" font-family="M400" font-size="17" fill="{t["muted"]}">{esc(d)}</text>'
                   for i, d in enumerate(p["desc"]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p["name"])} — {label.lower()}">
<style>{font_css((300,400,700,800))}
.pulse{{animation:pulse 1.8s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pulse{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
.tw{{animation:tw 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.35;transform:scale(.7)}}50%{{opacity:1;transform:scale(1)}}}}
.ill{{animation:bob 6s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translate(418px,66px) scale(1.06)}}50%{{transform:translate(418px,60px) scale(1.06)}}}}
.draw{{animation:draw 1s cubic-bezier(.6,0,.2,1) .3s both}}
@keyframes draw{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.ill{{transform:translate(418px,66px) scale(1.06)}}.draw{{clip-path:none !important}}}}
</style>
<defs>
  <clipPath id="panel"><rect x="16" y="16" width="{W-32}" height="168" rx="18"/></clipPath>
</defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="26" fill="{t["card"]}" stroke="{t["hair"]}" stroke-width="2"/>
<g clip-path="url(#panel)">
  <rect x="16" y="16" width="{W-32}" height="168" fill="{t["panel"]}"/>
  <circle cx="471" cy="118" r="70" fill="{a}" opacity=".07"/>
</g>
<text x="34" y="164" font-family="M300" font-size="92" letter-spacing="-4" fill="{t["text"]}" opacity=".9">{p["n"]}</text>
<rect x="34" y="34" width="{text_w("PROJECT / " + p["n"], 11, 700, 2)+24}" height="26" rx="13" fill="none" stroke="{t["hair"]}" stroke-width="1.5"/>
<text x="46" y="51.5" font-family="M700" font-size="11" letter-spacing="2" fill="{t["muted"]}">PROJECT / {p["n"]}</text>
<g class="ill">{ill(p["key"], a, t["panel"], t["muted"])}</g>
<g transform="translate({W-34-pill_w},34)">
  <rect width="{pill_w}" height="26" rx="13" fill="{t["card"]}" stroke="{t["hair"]}" stroke-width="1.5"/>
  {f'<circle class="pulse" cx="16" cy="13" r="4" fill="{dot}"/>' if st in ("active","dev") else ""}
  <circle cx="16" cy="13" r="4" fill="{dot}"/>
  <text x="28" y="17.5" font-family="M700" font-size="12" letter-spacing="2.4" fill="{t["text"] if st!="archived" else t["muted"]}">{label}</text>
</g>
<g class="draw">{brush(28, 233, title_w+12, 10, a, opacity=.85)}</g>
<text x="32" y="228" font-family="M800" font-size="32" letter-spacing="-0.5" fill="{t["text"]}">{esc(p["name"])}</text>
<text x="32" y="258" font-family="M700" font-size="12" letter-spacing="2.4" fill="{a}">{esc(p["meta"])}</text>
{desc}
<line x1="32" y1="{H-50}" x2="{W-32}" y2="{H-50}" stroke="{t["hair"]}" stroke-width="1.5"/>
<text x="32" y="{H-21}" font-family="M700" font-size="15" fill="{cta_col}">{esc(cta)}</text>
<g transform="translate({W-32-text_w("ANDROID",11,700,1.6)-22},{H-38})">
  <rect width="{text_w("ANDROID",11,700,1.6)+22}" height="24" rx="12" fill="{a}" fill-opacity=".14"/>
  <text x="11" y="16" font-family="M700" font-size="11" letter-spacing="1.6" fill="{a}">ANDROID</text>
</g>
</svg>'''
    save(f"card-{p['key']}-{theme}.svg", svg)

# =====================================================================
# FOOTER
# =====================================================================
def footer(theme):
    t = THEMES[theme]; W, H = 1200, 150
    line = "Calm. Sharp. Anime."
    lw = text_w(line, 22, 800, 0)
    cx = W / 2
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{line}">
<style>{font_css((400,700,800))}
.tw{{animation:tw 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.7)}}50%{{opacity:1;transform:scale(1)}}}}
.draw{{animation:draw 1.2s cubic-bezier(.6,0,.2,1) .2s both}}
@keyframes draw{{from{{clip-path:inset(0 50% 0 50%)}}to{{clip-path:inset(0 0 0 0)}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none !important;transition:none !important}}.draw{{clip-path:none !important}}}}
</style>
<line x1="24" y1="40" x2="{cx-40}" y2="40" stroke="{t["hair"]}" stroke-width="1.5"/>
<line x1="{cx+40}" y1="40" x2="{W-24}" y2="40" stroke="{t["hair"]}" stroke-width="1.5"/>
{crescent(cx, 40, 15, t["accent"])}
{sparkle(cx+22, 28, 5, t["accent"], "tw")}
<g class="draw">{brush(cx-lw/2-8, 104, lw+16, 10, t["accent"], opacity=.85)}</g>
<text x="{cx}" y="98" text-anchor="middle" font-family="M800" font-size="22" fill="{t["text"]}">{line}</text>
<text x="{cx}" y="130" text-anchor="middle" font-family="M700" font-size="12" letter-spacing="4" fill="{t["muted"]}">ZYKRAVE — THANKS FOR STOPPING BY</text>
</svg>'''
    save(f"footer-{theme}.svg", svg)

REPOS = {"anirumy": "https://github.com/Zykrave/Anirumy", "toolix": "https://github.com/Zykrave/ToolixHub",
         "kuro": "https://github.com/Zykrave/aniyomi-Kuro"}
for p in PROJECTS:
    if p["key"] in REPOS and p["status"] != "archived":
        p["repo"] = REPOS[p["key"]]

for th in THEMES:
    hero(th); footer(th)
    for k, n, ti in SECTIONS: header(th, k, n, ti)
    for p in PROJECTS: card(th, p)
print("done", len(os.listdir(OUT)), "files")
