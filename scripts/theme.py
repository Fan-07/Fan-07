import html

THEMES = {
    "dark": dict(bg="#1b1b1b", card="#242424", fg="#f3ece3", mute="#9b9389", accent="#e0b084", accent2="#a8764a", line="#333333"),
    "light": dict(bg="#f6f1ea", card="#ebe3d8", fg="#2a2420", mute="#7a6f63", accent="#b9783f", accent2="#8a5428", line="#d8cdbd"),
}

FONT = "'Google Sans','Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code',ui-monospace,Consolas,monospace"

CSS = """
text{font-family:%s}
.mono{font-family:%s}
.up{animation:up .8s cubic-bezier(.05,.7,.1,1) both}
.fade{animation:fade .9s ease both}
.bob{transform-box:fill-box;transform-origin:center;animation:bob 7s ease-in-out infinite}
.spin{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}
.wave{animation:wave 2.4s linear infinite}
.blink{animation:blink 1s step-end infinite}
@keyframes blink{50%%{opacity:0}}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes bob{0%%,100%%{transform:translateY(0)}50%%{transform:translateY(-10px)}}
@keyframes wave{from{transform:translateX(0)}to{transform:translateX(-48px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % (FONT, MONO)


def esc(s):
    return html.escape(str(s), quote=True)


def svg(w, h, label, body, t, clip=True):
    c = THEMES[t]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
        f"<title>{esc(label)}</title><style>{CSS}</style>"
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="32"/></clipPath>'
        f'<rect width="{w}" height="{h}" rx="32" fill="{c["bg"]}"/>'
        f'<g clip-path="url(#card)">{body}</g></svg>'
    )
