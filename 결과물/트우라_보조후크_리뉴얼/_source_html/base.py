A = 'file:///tmp/tw/ah/'

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Pretendard',sans-serif;color:#15171A;-webkit-font-smoothing:antialiased;word-break:keep-all}
.v{color:#D7FF1F}.w{color:#fff}.k{color:#15171A}.gr{color:#8A8F98}
.hl{background:linear-gradient(transparent 58%,#D7FF1F 58%,#D7FF1F 92%,transparent 92%);padding:0 6px}
.blk{font-weight:900;letter-spacing:-0.04em;line-height:1.08}
.xb{font-weight:800;letter-spacing:-0.03em}
.b{font-weight:700;letter-spacing:-0.02em}
.m{font-weight:500;letter-spacing:-0.02em}
.it{font-style:italic}
.c{text-align:center}
.pill{display:inline-block;border-radius:999px;font-weight:800;letter-spacing:-0.01em}
.dark{background:#15171A;color:#fff}
.grain{background:radial-gradient(circle at 50% 30%,#2a2e34 0%,#15171A 60%,#0c0d0f 100%)}
.slash{position:absolute;background:#D7FF1F;transform:skewX(-18deg)}
.ph{object-fit:cover;display:block}
.cap{position:absolute;font-weight:800;font-size:14px;letter-spacing:0.18em;color:#8A8F98}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;background:#D7FF1F;margin:0 4px}
"""

def page(body, w, h, extra=''):
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}
html,body{{width:{w}px;height:{h}px;overflow:hidden}}</style></head>
<body><div id='root' style='position:relative;width:{w}px;height:{h}px;overflow:hidden'>{body}</div></body></html>"""

CHECK = "<svg width='{s}' height='{s}' viewBox='0 0 24 24'><circle cx='12' cy='12' r='12' fill='{bg}'/><path d='M6.5 12.5l3.6 3.6 7.4-8' stroke='{fg}' stroke-width='2.8' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>"
XMARK = "<svg width='{s}' height='{s}' viewBox='0 0 24 24'><circle cx='12' cy='12' r='12' fill='{bg}'/><path d='M7.5 7.5l9 9M16.5 7.5l-9 9' stroke='{fg}' stroke-width='2.6' stroke-linecap='round'/></svg>"

def check(s=34, bg='#D7FF1F', fg='#15171A'):
    return CHECK.format(s=s, bg=bg, fg=fg)

def xmark(s=34, bg='#C9CCD1', fg='#fff'):
    return XMARK.format(s=s, bg=bg, fg=fg)

def badge(n):
    return f"<span class='pill' style='background:#15171A;color:#D7FF1F;font-size:22px;padding:10px 24px'>CHECK POINT {n}</span>"
