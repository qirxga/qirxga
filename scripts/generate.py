#!/usr/bin/env python3
"""Generates the profile cards (hero + technologies) in light and dark themes."""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
ICONS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None  # simple-icons package dir

NAME = "Alan D. Quiroga"
SITE = "alanquiroga.vercel.app"

THEMES = {
    "dark": dict(bg="#0d1016", card="#141923", stroke="#272e3c", grid_op=".5", glow=".5",
                 fg="#f2f4fb", muted="#99a1b3", accent="#7c8cff", chip_op=".14"),
    "light": dict(bg="#fbfbfe", card="#ffffff", stroke="#dfe2ec", grid_op=".7", glow=".38",
                  fg="#151924", muted="#596173", accent="#4656d6", chip_op=".10"),
}

FONT = ("text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}"
        ".m{font-family:ui-monospace,SFMono-Regular,'SF Mono',Consolas,'Liberation Mono',monospace}")


def hero(t):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="150" viewBox="0 0 840 150" role="img" aria-label="{NAME}"><style>{FONT}@keyframes a{{from{{transform:translate(150px,20px)}}to{{transform:translate(420px,100px)}}}}.a{{animation:a 22s ease-in-out infinite alternate}}@keyframes b{{from{{transform:translate(720px,130px)}}to{{transform:translate(430px,30px)}}}}.b{{animation:b 29s ease-in-out infinite alternate}}@keyframes c{{from{{transform:translate(420px,160px)}}to{{transform:translate(760px,50px)}}}}.c{{animation:c 37s ease-in-out infinite alternate}}@keyframes k{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}.k{{animation:k 1.1s step-end infinite}}@keyframes u{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}.u{{animation:u .9s ease-out both}}.v{{animation:u .9s .2s ease-out both}}</style>
<defs><radialGradient id="g0"><stop offset="0" stop-color="#7c8cff" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="#7c8cff" stop-opacity="0"/></radialGradient><radialGradient id="g1"><stop offset="0" stop-color="#2dd4bf" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/></radialGradient><radialGradient id="g2"><stop offset="0" stop-color="#f472b6" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="#f472b6" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{t['stroke']}" stroke-opacity="{t['grid_op']}"/></pattern>
<clipPath id="frame"><rect width="840" height="150" rx="18"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="840" height="150" fill="{t['bg']}"/><circle class="a" r="240" fill="url(#g0)"/><circle class="b" r="220" fill="url(#g1)"/><circle class="c" r="190" fill="url(#g2)"/><rect width="840" height="150" fill="url(#grid)"/>
<g class="u"><text x="36" y="78" font-size="55" font-weight="800" textLength="400" lengthAdjust="spacingAndGlyphs" fill="{t['fg']}">{NAME}</text>
<rect class="k" x="445" y="34" width="5" height="50" rx="2" fill="{t['accent']}"/></g>
<text class="m v" x="38" y="116" font-size="22" fill="{t['muted']}">{SITE}</text>
</g>
<rect x=".5" y=".5" width="839" height="149" rx="18" fill="none" stroke="{t['stroke']}"/></svg>
"""


# Same technologies and grouping as the reference README.
GROUPS = [
    ("frameworks &amp; platforms", [("Astro", "astro"), ("Next.js", "nextdotjs"), ("Vercel", "vercel"),
                                    ("React", "react"), ("Tailwind CSS", "tailwindcss")]),
    ("languages &amp; services", [("JavaScript", "javascript"), ("TypeScript", "typescript"),
                                  ("Supabase", "supabase"), ("Firebase", "firebase"),
                                  ("HTML5", "html5"), ("CSS3", "css")]),
    ("other", [("Python", "python"), ("Java", "openjdk"), ("SQL", "postgresql")]),
]

# Monochrome brands get the theme's foreground colour so they stay visible.
COLORS = {"astro": None, "nextdotjs": None, "vercel": None, "react": "#61DAFB",
          "tailwindcss": "#06B6D4", "javascript": "#F7DF1E", "typescript": "#3178C6",
          "supabase": "#3ECF8E", "firebase": "#FFCA28", "html5": "#E34F26", "css": "#1572B6",
          "python": "#3776AB", "openjdk": "#ED8B00", "postgresql": "#4479A1"}


def text_w(s, size=15):
    narrow, wide = set("ilj.,:;'|!fIt1 "), set("mwMWSCDGHNOQU")
    return sum(size * (0.3 if c in narrow else 0.78 if c in wide else 0.6) for c in s)


def icon_path(slug):
    svg = (ICONS / "icons" / f"{slug}.svg").read_text()
    return re.search(r'<path d="([^"]+)"', svg).group(1)


def tech(t, paths):
    rows, y = [], 34
    for label, items in GROUPS:
        rows.append(f'<text class="m" x="36" y="{y + 12}" font-size="13" fill="{t["muted"]}">{label}</text>')
        y += 24
        x = 36
        for name, slug in items:
            color = COLORS[slug] or t["fg"]
            w = round(14 + 18 + 8 + text_w(name) * 0.92 + 14)
            rows.append(
                f'<g transform="translate({x},{y})"><rect width="{w}" height="38" rx="10" fill="{color}" fill-opacity="{t["chip_op"]}" stroke="{color}" stroke-opacity=".35"/>'
                f'<path transform="translate(14,10) scale(.75)" fill="{color}" d="{paths[slug]}"/>'
                f'<text x="40" y="24.5" font-size="15" font-weight="600" fill="{t["fg"]}">{name}</text></g>')
            x += w + 10
        y += 38 + 24
    h = y - 24 + 30
    alt = "Technologies and skills: " + ", ".join(n for _, it in GROUPS for n, _ in it)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{h}" viewBox="0 0 840 {h}" role="img" aria-label="{alt}">'
            f'<style>{FONT}</style><rect x=".5" y=".5" width="839" height="{h - 1}" rx="18" fill="{t["card"]}" stroke="{t["stroke"]}"/>'
            + "".join(rows) + "</svg>\n")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    paths = {slug: icon_path(slug) for _, it in GROUPS for _, slug in it} if ICONS else None
    for name, t in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(hero(t))
        if paths:
            (OUT / f"tech-{name}.svg").write_text(tech(t, paths))
