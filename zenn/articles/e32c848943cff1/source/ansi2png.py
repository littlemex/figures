"""Render a tmux capture (.box.ansi) to PNG: monospace on black, characters kept as captured.
usage: ansi2png.py in.box.ansi out.png"""
import sys, re, html, glob, os
from playwright.sync_api import sync_playwright
PAL = ["#000000", "#cd3131", "#0dbc79", "#e5e510", "#2472c8", "#bc3fbc", "#11a8cd", "#e5e5e5"]
BRI = ["#666666", "#f14c4c", "#23d18b", "#f5f543", "#3b8eea", "#d670d6", "#29b8db", "#ffffff"]
DFG, DBG = "#cccccc", "#000000"


def render(text):
    out, st = [], dict(fg=None, bg=None, b=False, r=False)
    def span(s):
        fg = st["fg"]; bg = st["bg"]
        fgc = (BRI[fg] if st["b"] else PAL[fg]) if fg is not None else ("#ffffff" if st["b"] else DFG)
        bgc = PAL[bg] if bg is not None else DBG
        if st["r"]: fgc, bgc = bgc, fgc
        w = "font-weight:700;" if st["b"] else ""
        return f'<span style="color:{fgc};background:{bgc};{w}">{html.escape(s)}</span>'
    for line in text.split("\n"):
        parts = re.split(r"(\x1b\[[0-9;]*m)", line)
        buf = ""
        for p in parts:
            m = re.fullmatch(r"\x1b\[([0-9;]*)m", p)
            if not m:
                buf += span(p) if p else ""; continue
            codes = [int(c) if c else 0 for c in m.group(1).split(";")]
            for c in codes:
                if c == 0: st.update(fg=None, bg=None, b=False, r=False)
                elif c == 1: st["b"] = True
                elif c == 22: st["b"] = False
                elif c == 7: st["r"] = True
                elif c == 27: st["r"] = False
                elif 30 <= c <= 37: st["fg"] = c - 30
                elif c == 39: st["fg"] = None
                elif 40 <= c <= 47: st["bg"] = c - 40
                elif c == 49: st["bg"] = None
        out.append(buf)
    return "\n".join(out)


src, dst = sys.argv[1], sys.argv[2]
body = render(open(src, encoding="utf-8").read().rstrip("\n"))
doc = ("<!doctype html><meta charset=utf-8><style>body{margin:0;background:#000}"
       "pre{margin:0;padding:10px;display:inline-block;font:13px/15px Menlo,monospace;color:#ccc;background:#000;white-space:pre}</style>"
       f"<pre>{body}</pre>")
exe = sorted(glob.glob(os.path.expanduser('~/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell')))[-1]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe)
    pg = b.new_page(viewport={"width": 1700, "height": 900}, device_scale_factor=2, java_script_enabled=False)
    pg.set_content(doc); pg.locator("pre").screenshot(path=dst); b.close()
print(dst)
