"""Builds README.md and the pictures in assets/ from projects.json.

To change a project: edit projects.json, then run   python tools/build.py
It stops with a clear message if any text is too long for its box.
"""
import base64, json, os, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = json.load(open(os.path.join(ROOT, "projects.json"), encoding="utf-8"))
METRICS = json.load(open(os.path.join(HERE, "metrics.json"), encoding="utf-8"))
FONT = base64.b64encode(open(os.path.join(HERE, "archivo-sub.woff2"), "rb").read()).decode()

W = 800  # every picture is 800 wide, so text stays readable on a phone

THEMES = {
    "light": dict(card="#ffffff", border="#d1d9e0", ink="#1f2328", muted="#59636e", accent="#1f3bb3",
                  chip="#eaeefb", panel="#eef1f8", ticket="#ffffff", stub="#1f3bb3", stubink="#ffffff",
                  amber="#8a5a00", screen="#f6f8fc", phone="#14161f", alert="#ffffff"),
    "dark": dict(card="#151b23", border="#3d444d", ink="#f0f6fc", muted="#9198a1", accent="#9db0ff",
                 chip="#1d2650", panel="#0d1117", ticket="#212a44", stub="#5b78ff", stubink="#0d1117",
                 amber="#ffd23f", screen="#1b2236", phone="#4a5263", alert="#262f4a"),
}

problems = []


def width(text, style, size):
    adv = METRICS[style]["adv"]
    return sum(adv.get(ch, 0.6) for ch in text) * size


def fits(text, style, size, room, where):
    missing = sorted({ch for ch in text if ch not in METRICS[style]["adv"]})
    if missing:
        problems.append(f'"{text}" uses {"".join(missing)}, which the font in the pictures doesn\'t have ({where}). Use plain letters.')
    w = width(text, style, size)
    if w > room:
        problems.append(f'"{text}" is {w:.0f}px wide but only {room}px fit ({where}). Shorten it.')
    return w


def txt(x, y, text, style, size, fill, anchor="start", opacity=None):
    m = METRICS[style]
    op = f' fill-opacity="{opacity}"' if opacity else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{m["wght"]}" '
            f'style="font-variation-settings:\'wdth\' {m["wdth"]}" fill="{fill}"{op} '
            f'text-anchor="{anchor}">{escape(text)}</text>')


def svg(h, label, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>
@font-face{{font-family:"Archivo";src:url(data:font/woff2;base64,{FONT}) format("woff2");font-weight:100 900;font-stretch:62% 125%}}
text{{font-family:"Archivo","Arial Narrow",Arial,Helvetica,sans-serif}}
</style>
{body}
</svg>
'''


# ------------------------------------------------------------------ banner

def banner():
    p = []
    p.append('<defs><clipPath id="c"><rect width="800" height="300" rx="18"/></clipPath></defs>')
    p.append('<g clip-path="url(#c)">')
    p.append('<rect width="800" height="300" fill="#1f3bb3"/>')
    # a chip, with traces running off the edges
    cx, cy, s = 660, 150, 140
    x0, y0 = cx - s // 2, cy - s // 2
    tr = 'stroke="#ffffff" stroke-opacity="0.28" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    for i in range(5):
        x = x0 + 22 + i * 24
        p.append(f'<path d="M{x} {y0 - 10} V{y0 - 30 - (i % 2) * 18} l{-14 + i * 7} -18 V-10" {tr}/>')
        p.append(f'<path d="M{x} {y0 + s + 10} V{y0 + s + 34 + (i % 3) * 10} l{10 - i * 5} 16 V310" {tr}/>')
        y = y0 + 22 + i * 24
        p.append(f'<path d="M{x0 + s + 10} {y} H{x0 + s + 40 + (i % 2) * 20} l14 {-8 + i * 4} H810" {tr}/>')
    for i in range(5):
        x = x0 + 22 + i * 24
        y = y0 + 22 + i * 24
        p.append(f'<rect x="{x - 4}" y="{y0 - 12}" width="8" height="12" rx="2" fill="#ffffff" fill-opacity="0.7"/>')
        p.append(f'<rect x="{x - 4}" y="{y0 + s}" width="8" height="12" rx="2" fill="#ffffff" fill-opacity="0.7"/>')
        p.append(f'<rect x="{x0 + s}" y="{y - 4}" width="12" height="8" rx="2" fill="#ffffff" fill-opacity="0.7"/>')
        p.append(f'<rect x="{x0 - 12}" y="{y - 4}" width="12" height="8" rx="2" fill="#ffffff" fill-opacity="0.7"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" rx="14" fill="#162a8c" stroke="#ffffff" stroke-opacity="0.5" stroke-width="2"/>')
    d = 78
    dx, dy = cx - d // 2, cy - d // 2
    p.append(f'<rect x="{dx}" y="{dy}" width="{d}" height="{d}" rx="8" fill="#ffd23f"/>')
    for r in range(4):
        for c in range(4):
            p.append(f'<rect x="{dx + 9 + c * 16}" y="{dy + 9 + r * 16}" width="12" height="12" rx="2" fill="#1f3bb3" fill-opacity="{0.85 if (r + c) % 3 else 0.45}"/>')
    p.append('</g>')
    # words
    left = 40
    room = x0 - 40 - left
    fits(DATA["name"], "title", 84, room, "banner name")
    p.append(txt(left, 128, DATA["name"], "title", 84, "#ffffff"))
    fits(DATA["role"], "body", 23, room, "banner role")
    p.append(txt(left, 172, DATA["role"], "body", 23, "#ffffff", opacity=0.88))
    if len(DATA["tagline"]) > 2:
        problems.append('"tagline" can have at most 2 lines.')
    for i, line in enumerate(DATA["tagline"]):
        fits(line, "bold", 27, room, "banner tagline")
        p.append(txt(left, 224 + i * 34, line, "bold", 27, "#ffffff"))
    label = f'{DATA["name"]}. {DATA["role"]}. {" ".join(DATA["tagline"])}'
    return svg(300, label, "\n".join(p))


# ------------------------------------------------------------------ project art

def ticket_art(t):
    p = [f'<g transform="translate(486 84) rotate(-4 150 105)">',
         f'<rect x="6" y="10" width="290" height="210" rx="14" fill="#000" fill-opacity="0.12"/>',
         f'<rect x="0" y="0" width="90" height="210" rx="14" fill="{t["stub"]}"/>',
         f'<rect x="76" y="0" width="214" height="210" rx="14" fill="{t["ticket"]}"/>',
         f'<rect x="76" y="0" width="20" height="210" fill="{t["ticket"]}"/>',
         f'<line x1="90" y1="8" x2="90" y2="202" stroke="{t["stubink"]}" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="6 6"/>',
         f'<circle cx="90" cy="0" r="10" fill="{t["panel"]}"/><circle cx="90" cy="210" r="10" fill="{t["panel"]}"/>',
         txt(45, 100, "Sat", "bold", 22, t["stubink"], "middle"),
         txt(45, 124, "Dec 19", "small", 15, t["stubink"], "middle", 0.9)]
    fits("4:00 – 10:00 PM", "big", 25, 178, "ticket time")
    p += [txt(106, 48, "4:00 – 10:00 PM", "big", 25, t["ink"]),
          txt(106, 74, "Ana’s shift, 6 hours", "body", 15, t["muted"]),
          f'<circle cx="111" cy="101" r="5" fill="{t["amber"]}"/>',
          txt(122, 106, "Ben picked it up", "bold", 15, t["amber"]),
          f'<rect x="106" y="134" width="172" height="46" rx="11" fill="#16804f"/>',
          txt(192, 163, "Approve", "bold", 18, "#ffffff", "middle"),
          '</g>']
    return "\n".join(p)


def phone_art(t):
    px, py, pw, ph = 530, 40, 200, 324
    p = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="28" fill="{t["phone"]}"/>',
         f'<rect x="{px + 8}" y="{py + 8}" width="{pw - 16}" height="{ph - 16}" rx="21" fill="{t["screen"]}"/>',
         f'<rect x="{px + pw / 2 - 24}" y="{py + 16}" width="48" height="8" rx="4" fill="{t["phone"]}"/>',
         f'<circle cx="{px + 30}" cy="{py + 56}" r="11" fill="#d1242f"/>',
         f'<path d="M{px + 25} {py + 51} l10 10 M{px + 35} {py + 51} l-10 10" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>',
         txt(px + 48, py + 54, "Missed call", "bold", 15, t["ink"]),
         txt(px + 48, py + 72, "(972) 555-0142", "small", 13, t["muted"])]
    bx, by, bw = px + 18, py + 96, pw - 36
    lines = ["Sorry we missed", "your call! Book a", "time here:", "cal.com/ace"]
    for ln in lines:
        fits(ln, "body", 15, bw - 24, "phone bubble")
    bh = 22 + len(lines) * 20
    p.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="{t["stub"]}"/>')
    for i, ln in enumerate(lines):
        p.append(txt(bx + 12, by + 28 + i * 20, ln, "body", 15, t["stubink"]))
    p.append(txt(px + pw / 2, by + bh + 24, "Sent automatically", "small", 13, t["muted"], "middle"))
    ay = by + bh + 42
    p.append(f'<rect x="{bx}" y="{ay}" width="{bw}" height="58" rx="12" fill="{t["alert"]}" stroke="{t["border"]}"/>')
    fits("To the owner:", "bold", 13, bw - 24, "phone alert")
    fits("New voicemail (42s)", "body", 14, bw - 24, "phone alert")
    p.append(txt(bx + 12, ay + 23, "To the owner:", "bold", 13, t["muted"]))
    p.append(txt(bx + 12, ay + 43, "New voicemail (42s)", "body", 14, t["ink"]))
    return "\n".join(p)


def card(proj, theme):
    t = THEMES[theme]
    H = 400
    p = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="2"/>',
         ]
    if proj.get("art", "none") != "none":
        p.append(f'<rect x="460" y="20" width="320" height="{H - 40}" rx="14" fill="{t["panel"]}"/>')
    room = (460 if proj.get("art", "none") != "none" else W) - 36 - 24
    fits(proj["name"], "title", 62, room, f'{proj["slug"]} title')
    p.append(txt(36, 90, proj["name"], "title", 62, t["ink"]))
    for i, ln in enumerate(proj["line"]):
        fits(ln, "body", 26, room, f'{proj["slug"]} line')
        p.append(txt(36, 138 + i * 34, ln, "body", 26, t["muted"]))
    if len(proj["line"]) > 2:
        problems.append(f'{proj["slug"]}: "line" can have at most 2 lines.')
    if len(proj["proof"]) > 3:
        problems.append(f'{proj["slug"]}: "proof" can have at most 3 items.')
    y = 204
    for chip in proj["proof"]:
        w = fits(chip, "bold", 25, room - 44, f'{proj["slug"]} proof') + 44
        p.append(f'<rect x="36" y="{y}" width="{w:.0f}" height="48" rx="24" fill="{t["chip"]}"/>')
        p.append(txt(58, y + 33, chip, "bold", 25, t["accent"]))
        y += 56
    art = proj.get("art", "none")
    if art == "ticket":
        p.append(ticket_art(t))
    elif art == "phone":
        p.append(phone_art(t))
    elif art != "none":
        problems.append(f'{proj["slug"]}: "art" must be "ticket", "phone" or "none".')
    label = f'{proj["name"]}: {" ".join(proj["line"])} {". ".join(proj["proof"])}.'
    return svg(H, label, "\n".join(p))


# ------------------------------------------------------------------ README

def picture(slug, alt, href=None):
    pic = (f'<picture>\n'
           f'  <source media="(prefers-color-scheme: dark)" srcset="assets/{slug}-dark.svg">\n'
           f'  <img src="assets/{slug}-light.svg" alt="{escape(alt)}" width="100%">\n'
           f'</picture>')
    return f'<a href="{escape(href)}">\n{pic}\n</a>' if href else pic


def readme():
    d = DATA
    out = ["<!-- Made by tools/build.py from projects.json. To change this page, edit projects.json and run: python tools/build.py -->", ""]
    out += [f'<img src="assets/banner.svg" alt="{escape(d["name"])}. {escape(d["role"])}. {escape(" ".join(d["tagline"]))}" width="100%">', ""]
    if d.get("website"):
        out += [f'**Website: [{escape(d["website"].replace("https://", "").rstrip("/"))}]({escape(d["website"])})**', ""]
    out += ["## Projects", ""]
    for pr in d["projects"]:
        alt = f'{pr["name"]}: {" ".join(pr["line"])} {". ".join(pr["proof"])}.'
        out += [picture(pr["slug"], alt, pr["repo"]), ""]
        out += [pr["about"], ""]
        links = []
        if pr.get("live"):
            links.append(f'**[Try the live app]({pr["live"]})**')
        links.append(f'[Read the code]({pr["repo"]})')
        out += [" &nbsp;|&nbsp; ".join(links) + f' &nbsp;|&nbsp; {pr["stack"]}', "", "<br>", ""]
    if d.get("tests_note"):
        out += [f'<sub>{escape(d["tests_note"])}</sub>', ""]
    if d.get("status"):
        out += ["## Status", "", d["status"], ""]
    out += ["## Right now", ""]
    out += [f"- **{k}:** {v}" for k, v in d["now"]] + [""]
    if d.get("linkedin"):
        out += ["## Contact", "", f'[LinkedIn]({d["linkedin"]})', ""]
    else:
        out += ["<!-- Add your LinkedIn: put the link in projects.json under \"linkedin\", then run python tools/build.py -->", ""]
    return "\n".join(out)


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    files = {"assets/banner.svg": banner()}
    for pr in DATA["projects"]:
        for theme in THEMES:
            files[f'assets/{pr["slug"]}-{theme}.svg'] = card(pr, theme)
    files["README.md"] = readme()
    if problems:
        print("Nothing was written. Fix these first:")
        for pb in problems:
            print("  - " + pb)
        sys.exit(1)
    # Remove pictures of projects that were taken out of projects.json
    adir = os.path.join(ROOT, "assets")
    for f in os.listdir(adir):
        if f.endswith(".svg") and f"assets/{f}" not in files:
            os.remove(os.path.join(adir, f))
    for name, content in files.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    print(f"Built {len(files)} files.")


main()
