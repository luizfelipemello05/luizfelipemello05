#!/usr/bin/env python3
"""Generate dark.svg / light.svg GitHub profile hero banners from one template."""
import pathlib

OUT = pathlib.Path("/Users/luizfelipemello/Desktop/profile-github")

ASCII_LINES = [
    ".:=*#%%%%%%#*=:.",
    ":+#%%%%%%%%%%%%%%#+:",
    "=%%%%%%%%%%%%%%%%%%%%=",
    "#%%%%#+=-:......:-=+#%%%%#",
    "%%%%*:.            .:*%%%%",
    "%%%%:  =#@@#=    =#@@#=  :%%%%",
    "%%%%:   -==-      -==-   :%%%%",
    "*%%%%.         ::        .%%%%*",
    ".#%%%%-      .+%%+.     -%%%%#.",
    ".+%%%%#=:..        ..:=#%%%%+.",
    ":+#%%%%%%%%%%%%%%%%#+:",
    ".:=*#%%%%%%#*=:.",
]

PHRASES = [
    "DevOps Engineer",
    "Full Stack Developer",
    "Security Enthusiast",
    "Open Source Contributor",
    "AI Enthusiast",
]

DARK = {
    "__BG__": "#030712", "__PANEL__": "#0F172A", "__PANEL2__": "#1E293B",
    "__BORDER__": "rgba(255,255,255,0.08)", "__TEXT__": "#F8FAFC", "__MUTED__": "#94A3B8",
    "__A1__": "#7C3AED", "__A2__": "#22D3EE", "__A3__": "#10B981",
    "__BLOBOP__": "0.16", "__SCANOP__": "0.05", "__REFOP__": "0.07",
    "__PILLTEXT__": "#E2E8F0", "__NOISEOP__": "0.05",
}
LIGHT = {
    "__BG__": "#FFFFFF", "__PANEL__": "#F8FAFC", "__PANEL2__": "#EEF2F7",
    "__BORDER__": "rgba(15,23,42,0.08)", "__TEXT__": "#0F172A", "__MUTED__": "#475569",
    "__A1__": "#2563EB", "__A2__": "#06B6D4", "__A3__": "#10B981",
    "__BLOBOP__": "0.10", "__SCANOP__": "0.04", "__REFOP__": "0.55",
    "__PILLTEXT__": "#334155", "__NOISEOP__": "0.03",
}

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def ascii_block():
    out = []
    for i, line in enumerate(ASCII_LINES):
        y = 112 + i * 21
        t = 0.3 + i * 0.12
        out.append(
            f'<text x="236" y="{y}" text-anchor="middle" xml:space="preserve" '
            f'font-family="{MONO}" font-size="13" fill="url(#asciiGrad)" opacity="0">{line}'
            f'<animate attributeName="opacity" values="0;1" calcMode="discrete" dur="0.05s" begin="{t:.2f}s" fill="freeze"/></text>'
        )
    return "\n".join(out)


def phrase_block():
    defs, texts = [], []
    n, dur, w = len(PHRASES), 15.0, 270
    for i, p in enumerate(PHRASES):
        s = i / n
        if i == 0:
            kt, vals = "0;0.09;0.185;0.2;1", f"0;{w};{w};0;0"
        elif i == n - 1:
            kt, vals = f"0;{s:.2f};{s+0.09:.2f};{s+0.185:.3f};1", f"0;0;{w};{w};0"
        else:
            kt = f"0;{s:.2f};{s+0.09:.2f};{s+0.185:.3f};{s+0.2:.2f};1"
            vals = f"0;0;{w};{w};0;0"
        defs.append(
            f'<mask id="pm{i}"><rect x="518" y="172" height="34" width="0" fill="#fff">'
            f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" dur="{dur}s" begin="1.4s" repeatCount="indefinite"/></rect></mask>'
        )
        texts.append(
            f'<text x="522" y="197" font-family="{MONO}" font-size="17" fill="__TEXT__" mask="url(#pm{i})">{p} &#9615;</text>'
        )
    return "\n".join(defs), "\n".join(texts)


def reveal(begin):
    return (f'<animate attributeName="opacity" values="0;1" calcMode="discrete" '
            f'dur="0.05s" begin="{begin}s" fill="freeze"/>')


def info_block():
    rows = [
        ("location:", "Brazil &#127463;&#127479;"),
        ("education:", "Computer Science"),
        ("focus:", "DevOps &#183; Security &#183; AI"),
        ("portfolio:", "github.com/luizfelipemello05"),
        ("email:", "luizfelipemello05@gmail.com"),
    ]
    out = []
    for i, (k, v) in enumerate(rows):
        y = 262 + i * 27
        t = 2.0 + i * 0.25
        out.append(
            f'<g opacity="0">{reveal(t)}'
            f'<text x="522" y="{y}" font-family="{MONO}" font-size="14" fill="__MUTED__">{k}</text>'
            f'<text x="676" y="{y}" font-family="{MONO}" font-size="14" fill="__TEXT__">{v}</text></g>'
        )
    return "\n".join(out)


def pill(x, y, w, label, t, pulse):
    cx = x + w / 2
    return (
        f'<g opacity="0">{reveal(t)}'
        f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="__PANEL2__" '
        f'stroke="url(#accent)" stroke-opacity="0.45" stroke-width="1">'
        f'<animate attributeName="stroke-opacity" values="0.3;0.75;0.3" dur="3.4s" begin="{pulse}s" repeatCount="indefinite"/></rect>'
        f'<text x="{cx}" y="{y + 20}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="__PILLTEXT__">{label}</text></g>'
    )


def pills_block():
    row1 = [("TypeScript", 102), ("React", 63), ("Next.js", 79), ("Node.js", 79), ("Python", 71)]
    row2 = [("Docker", 71), ("Kubernetes", 102), ("Terraform", 94), ("AWS", 47), ("Postgres", 86), ("Git", 47)]
    out, t = [], 3.4
    for row, y in ((row1, 412), (row2, 452)):
        x = 500
        for label, w in row:
            out.append(pill(x, y, w, label, round(t, 2), round((t * 1.7) % 3, 2)))
            x += w + 10
            t += 0.1
    return "\n".join(out)


def socials_block():
    items = [("gh", 13), ("in", 13), ("x", 13), ("www", 10)]
    out = []
    for i, (label, fs) in enumerate(items):
        x = 500 + i * 56
        t = 4.6 + i * 0.15
        out.append(
            f'<g opacity="0">{reveal(t)}'
            f'<rect x="{x}" y="504" width="40" height="40" rx="12" fill="__PANEL2__" '
            f'stroke="url(#accent)" stroke-opacity="0.4" stroke-width="1">'
            f'<animate attributeName="stroke-opacity" values="0.25;0.7;0.25" dur="4s" begin="{i * 0.8}s" repeatCount="indefinite"/></rect>'
            f'<text x="{x + 20}" y="529" text-anchor="middle" font-family="{MONO}" font-size="{fs}" '
            f'fill="url(#accent)">{label}</text></g>'
        )
    return "\n".join(out)


def particles():
    pts = [(150, 480, "__A2__", 11, 2), (320, 90, "__A1__", 14, 1.5), (620, 520, "__A3__", 12, 2),
           (880, 100, "__A2__", 16, 1.5), (1060, 420, "__A1__", 13, 2), (760, 300, "__A3__", 15, 1.5)]
    out = []
    for i, (x, y, c, d, r) in enumerate(pts):
        out.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="0.4">'
            f'<animateMotion path="M0,0 C 25,-45 -25,-95 0,-150 C 25,-95 -25,-45 0,0" dur="{d}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.15;0.55;0.15" dur="{d / 2}s" begin="{i * 0.7}s" repeatCount="indefinite"/></circle>'
        )
    return "\n".join(out)


PHRASE_DEFS, PHRASE_TEXTS = phrase_block()

TEMPLATE = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 610" width="1180" height="610" role="img" aria-label="Luiz Felipe Mello - profile banner">
<title>Luiz Felipe Mello</title>
<defs>
<clipPath id="canvas"><rect x="0" y="0" width="1180" height="610" rx="24"/></clipPath>
<linearGradient id="accent" x1="0" y1="0" x2="1180" y2="0" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="__A1__"><animate attributeName="stop-color" values="__A1__;__A2__;__A3__;__A1__" dur="9s" repeatCount="indefinite"/></stop>
<stop offset="0.5" stop-color="__A2__"><animate attributeName="stop-color" values="__A2__;__A3__;__A1__;__A2__" dur="9s" repeatCount="indefinite"/></stop>
<stop offset="1" stop-color="__A3__"><animate attributeName="stop-color" values="__A3__;__A1__;__A2__;__A3__" dur="9s" repeatCount="indefinite"/></stop>
</linearGradient>
<linearGradient id="shimmer" x1="0" y1="0" x2="1180" y2="610" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="__A1__" stop-opacity="0.7"/>
<stop offset="0.5" stop-color="__A2__" stop-opacity="0.15"/>
<stop offset="1" stop-color="__A3__" stop-opacity="0.7"/>
<animateTransform attributeName="gradientTransform" type="rotate" from="0 590 305" to="360 590 305" dur="14s" repeatCount="indefinite"/>
</linearGradient>
<linearGradient id="asciiGrad" x1="236" y1="90" x2="236" y2="440" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="__A2__"><animate attributeName="stop-color" values="__A2__;__A1__;__A2__" dur="7s" repeatCount="indefinite"/></stop>
<stop offset="1" stop-color="__A1__"><animate attributeName="stop-color" values="__A1__;__A2__;__A1__" dur="7s" repeatCount="indefinite"/></stop>
</linearGradient>
<linearGradient id="nameGrad" x1="498" y1="0" x2="960" y2="0" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="__TEXT__"/><stop offset="0.6" stop-color="__A2__"/><stop offset="1" stop-color="__A1__"/>
</linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="__A2__" stop-opacity="0"/>
<stop offset="0.5" stop-color="__A2__" stop-opacity="__SCANOP__"/>
<stop offset="1" stop-color="__A2__" stop-opacity="0"/>
</linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="0.35" y2="1">
<stop offset="0" stop-color="#FFFFFF" stop-opacity="__REFOP__"/>
<stop offset="0.35" stop-color="#FFFFFF" stop-opacity="0"/>
</linearGradient>
<filter id="blur" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
<feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="noise"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
{PHRASE_DEFS}
</defs>

<g clip-path="url(#canvas)">
<rect width="1180" height="610" fill="__BG__"/>
<circle cx="190" cy="110" r="240" fill="__A1__" opacity="__BLOBOP__" filter="url(#blur)">
<animate attributeName="cx" values="190;260;190" dur="16s" repeatCount="indefinite"/>
<animate attributeName="cy" values="110;180;110" dur="19s" repeatCount="indefinite"/></circle>
<circle cx="1010" cy="140" r="230" fill="__A2__" opacity="__BLOBOP__" filter="url(#blur)">
<animate attributeName="cx" values="1010;930;1010" dur="18s" repeatCount="indefinite"/>
<animate attributeName="cy" values="140;220;140" dur="15s" repeatCount="indefinite"/></circle>
<circle cx="690" cy="570" r="250" fill="__A3__" opacity="__BLOBOP__" filter="url(#blur)">
<animate attributeName="cx" values="690;780;690" dur="21s" repeatCount="indefinite"/></circle>
{particles()}
<rect width="1180" height="610" filter="url(#noise)" opacity="__NOISEOP__"/>
<rect x="0" y="-140" width="1180" height="140" fill="url(#scan)">
<animateTransform attributeName="transform" type="translate" from="0 0" to="0 890" dur="8s" repeatCount="indefinite"/></rect>

<!-- left glass panel -->
<rect x="36" y="36" width="400" height="538" rx="20" fill="__PANEL__" fill-opacity="0.78" stroke="__BORDER__" stroke-width="1"/>
<rect x="36" y="36" width="400" height="538" rx="20" fill="url(#glass)">
<animate attributeName="opacity" values="0.75;1;0.75" dur="7s" repeatCount="indefinite"/></rect>

<!-- right terminal panel -->
<rect x="460" y="36" width="684" height="538" rx="20" fill="__PANEL__" fill-opacity="0.78" stroke="__BORDER__" stroke-width="1"/>
<rect x="460" y="36" width="684" height="538" rx="20" fill="url(#glass)">
<animate attributeName="opacity" values="0.75;1;0.75" dur="8s" repeatCount="indefinite"/></rect>
<line x1="460" y1="78" x2="1144" y2="78" stroke="__BORDER__" stroke-width="1"/>
<circle cx="488" cy="57" r="5.5" fill="#FF5F57"/><circle cx="508" cy="57" r="5.5" fill="#FEBC2E"/><circle cx="528" cy="57" r="5.5" fill="#28C840"/>
<text x="802" y="62" text-anchor="middle" font-family="{MONO}" font-size="12" fill="__MUTED__">luiz@github: ~ (zsh)</text>

<!-- ASCII portrait -->
<text x="56" y="66" font-family="{MONO}" font-size="11" fill="__MUTED__">~/portrait.ascii</text>
<g filter="url(#glow)">
<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="6s" repeatCount="indefinite"/>
{ascii_block()}
<text x="76" y="404" font-family="{MONO}" font-size="14" fill="__MUTED__" opacity="0">$ whoami{reveal(2.0)}</text>
<text x="76" y="430" font-family="{MONO}" font-size="15" fill="url(#accent)" opacity="0">luizfelipemello05{reveal(2.3)}</text>
<rect x="234" y="417" width="9" height="16" fill="__A2__" opacity="0">
<animate attributeName="opacity" values="0.9;0" calcMode="discrete" dur="1.1s" begin="2.3s" repeatCount="indefinite"/></rect>
</g>
<circle cx="84" cy="536" r="4" fill="__A3__">
<animate attributeName="opacity" values="1;0.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="98" y="540" font-family="{MONO}" font-size="12" fill="__MUTED__">online &#8212; building things</text>
<!-- local scanline over portrait -->
<rect x="36" y="20" width="400" height="60" fill="url(#scan)" opacity="0.9">
<animateTransform attributeName="transform" type="translate" from="0 0" to="0 560" dur="5s" repeatCount="indefinite"/></rect>

<!-- terminal content -->
<g opacity="0">{reveal(0.5)}
<text x="500" y="120" font-family="{SANS}" font-size="18" fill="__MUTED__">Hi &#128075;, I&#8217;m</text></g>
<g opacity="0" filter="url(#glow)">{reveal(0.9)}
<text x="498" y="160" font-family="{SANS}" font-size="38" font-weight="700" fill="url(#nameGrad)">Luiz Felipe Mello</text></g>
<text x="500" y="197" font-family="{MONO}" font-size="18" font-weight="700" fill="url(#accent)" opacity="0">&#10095;{reveal(1.4)}</text>
{PHRASE_TEXTS}

<text x="500" y="234" font-family="{MONO}" font-size="13" fill="__MUTED__" opacity="0">$ cat ~/profile.yaml{reveal(1.8)}</text>
{info_block()}

<text x="500" y="400" font-family="{MONO}" font-size="13" fill="__MUTED__" opacity="0">$ ls skills/{reveal(3.2)}</text>
{pills_block()}
{socials_block()}
</g>

<!-- borders -->
<rect x="1" y="1" width="1178" height="608" rx="23" stroke="__BORDER__" stroke-width="1.5" fill="none"/>
<rect x="1" y="1" width="1178" height="608" rx="23" stroke="url(#shimmer)" stroke-width="1.5" fill="none"/>
</svg>
"""


def render(palette, name):
    svg = TEMPLATE
    for k, v in palette.items():
        svg = svg.replace(k, v)
    assert "__" not in svg, f"unreplaced token in {name}"
    (OUT / name).write_text(svg)
    print(f"{name}: {len(svg) / 1024:.1f} KB")


render(DARK, "dark.svg")
render(LIGHT, "light.svg")
