"""Builds the static cards (hero, socials, about, stack, projects, wave)."""
import math
from pathlib import Path
from theme import THEMES, svg, esc, CSS, FONT

OUT = Path(__file__).resolve().parent.parent / "assets"

PROJECTS = [
    dict(key="sono", name="sono", lang="Rust",
         lines=["a music player with a dot-matrix visualizer", "that hides encrypted messages in sound,", "readable in its spectrogram."]),
    dict(key="nowcast", name="nowcast", lang="Python",
         lines=["weather for the next few hours, checked", "along your route at the time you'll be", "there. will you get wet on the way?"]),
]
STACK = ["Rust", "Python", "JavaScript", "TypeScript", "Lua", "HTML", "CSS", "Git", "Tauri", "Electron", "FastAPI"]
SOCIALS = [("discord", 190), ("website", 190), ("linkedin", 190)]


def write(name, t, content):
    (OUT / f"{name}-{t}.svg").write_text(content)


def hero(t):
    c = THEMES[t]
    body = (
        f'<circle class="bob" cx="720" cy="70" r="90" fill="{c["accent"]}" opacity=".16"/>'
        f'<circle class="bob" cx="790" cy="250" r="60" fill="{c["accent2"]}" opacity=".18" style="animation-delay:-3s"/>'
        f'<circle class="spin" cx="640" cy="230" r="34" fill="none" stroke="{c["accent"]}" stroke-width="3" stroke-dasharray="6 10" opacity=".6"/>'
        f'<text class="up mono" x="56" y="70" font-size="20" fill="{c["mute"]}">hi,</text>'
        f'<text class="up" x="52" y="170" font-size="104" font-weight="800" fill="{c["fg"]}" style="animation-delay:.1s">i am <tspan fill="{c["accent"]}">fawn</tspan></text>'
        f'<text class="fade" x="56" y="228" font-size="24" fill="{c["mute"]}" style="animation-delay:.5s">steganography, cryptanalysis, and the tools in between<tspan class="blink" fill="{c["accent"]}">_</tspan></text>'
    )
    return svg(840, 300, "i am fawn", body, t)


def social(label, w, t):
    c = THEMES[t]
    body = (
        f'<rect width="{w}" height="64" fill="{c["card"]}"/>'
        f'<circle cx="34" cy="32" r="8" fill="{c["accent"]}"/>'
        f'<text x="58" y="40" font-size="22" font-weight="600" fill="{c["fg"]}">{esc(label)}</text>'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="64" viewBox="0 0 {w} 64" role="img" aria-label="{esc(label)}">'
        f"<title>{esc(label)}</title><style>{CSS}</style>"
        f'<clipPath id="card"><rect width="{w}" height="64" rx="32"/></clipPath><g clip-path="url(#card)">{body}</g></svg>'
    )


def about(t):
    c = THEMES[t]
    rows = [
        ("who", "Prabhav, college student in kathmandu"),
        ("what", "steganography in audio, cryptanalysis of ciphers"),
        ("how", "solo projects, mostly rust and python"),
    ]
    body = f'<text class="up" x="48" y="72" font-size="14" letter-spacing="3" fill="{c["accent"]}" font-weight="700">ABOUT</text>'
    y = 130
    for i, (k, v) in enumerate(rows):
        d = f"animation-delay:{.15 * i:.2f}s"
        body += (
            f'<text class="up mono" x="48" y="{y}" font-size="20" fill="{c["mute"]}" style="{d}">{k}</text>'
            f'<text class="up" x="140" y="{y}" font-size="24" font-weight="600" fill="{c["fg"]}" style="{d}">{esc(v)}</text>'
        )
        y += 52
    return svg(840, 290, "about", body, t)


def stack(t):
    c = THEMES[t]
    body = f'<text class="up" x="48" y="64" font-size="14" letter-spacing="3" fill="{c["accent"]}" font-weight="700">TECH STACK</text>'
    x, y, i = 48, 90, 0
    for s in STACK:
        w = int(len(s) * 12.5 + 44)
        if x + w > 792:
            x, y = 48, y + 56
        body += (
            f'<g class="up" style="animation-delay:{.05 * i:.2f}s"><rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="{c["card"]}"/>'
            f'<text x="{x + w / 2}" y="{y + 28}" font-size="19" font-weight="600" text-anchor="middle" fill="{c["fg"]}">{esc(s)}</text></g>'
        )
        x += w + 12
        i += 1
    return svg(840, y + 42 + 40, "tech stack", body, t)


def project(p, t):
    c = THEMES[t]
    body = (
        f'<circle class="bob" cx="330" cy="40" r="70" fill="{c["accent"]}" opacity=".14"/>'
        f'<text class="up" x="32" y="68" font-size="36" font-weight="800" fill="{c["fg"]}">{esc(p["name"])}</text>'
        f'<rect x="32" y="86" width="{len(p["lang"]) * 11 + 28}" height="30" rx="15" fill="{c["card"]}"/>'
        f'<text x="{32 + (len(p["lang"]) * 11 + 28) / 2}" y="107" font-size="15" font-weight="600" text-anchor="middle" fill="{c["accent"]}">{esc(p["lang"])}</text>'
    )
    for i, ln in enumerate(p["lines"]):
        body += f'<text class="fade" x="32" y="{156 + i * 28}" font-size="18" fill="{c["mute"]}" style="animation-delay:{.2 + .15 * i:.2f}s">{esc(ln)}</text>'
    body += f'<text x="32" y="256" font-size="16" font-weight="700" fill="{c["accent"]}">view on github  →</text>'
    return svg(410, 280, p["name"], body, t)


def wave(t):
    c = THEMES[t]
    pts = " ".join(f'{"M" if x == 0 else "L"}{x} {14 + 5 * math.sin(x / 8 * math.pi / 2 * 1):.1f}' for x in range(0, 936, 4))
    # period 48px: sin(2*pi*x/48)
    pts = " ".join(f'{"M" if x == 0 else "L"}{x} {14 + 5 * math.sin(2 * math.pi * x / 48):.1f}' for x in range(0, 936, 4))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="28" viewBox="0 0 840 28" role="img" aria-label="divider">'
        f"<title>divider</title><style>{CSS}</style>"
        f'<clipPath id="w"><rect width="840" height="28"/></clipPath><g clip-path="url(#w)">'
        f'<path class="wave" d="{pts}" fill="none" stroke="{c["accent"]}" stroke-width="3" stroke-linecap="round" opacity=".7"/></g></svg>'
    )


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for t in THEMES:
        write("hero", t, hero(t))
        write("about", t, about(t))
        write("stack", t, stack(t))
        write("wave", t, wave(t))
        for i, (lab, w) in enumerate(SOCIALS, 1):
            write(f"social-{i}", t, social(lab, w, t))
        for p in PROJECTS:
            write(f"project-{p['key']}", t, project(p, t))
    print("ok")
