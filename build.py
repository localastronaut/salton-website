#!/usr/bin/env python3
"""Builds the single-file version of the site.

index.html is the source and loads its pictures, fonts and audio from assets/.
This writes "SALTON Website (single file).html" with all of those embedded, so
it opens correctly anywhere: a preview pane, an email attachment, another Mac.
Run:  python3 build.py
"""
import base64, io, mimetypes, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "index.html"), encoding="utf-8").read()
SMALL = {"tide-line.jpg", "one-more-pass.jpg", "wolf-reflection.jpg", "after-the-heat.jpg", "heat-keeper.jpg"}

def data_uri(rel):
    path = os.path.join(here, rel)
    name = os.path.basename(rel)
    raw = open(path, "rb").read()
    if name in SMALL:
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(raw)).convert("RGB"); im.thumbnail((820, 820))
            buf = io.BytesIO(); im.save(buf, "JPEG", quality=80, optimize=True); raw = buf.getvalue()
        except ImportError:
            pass
    mime = {".ttf": "font/ttf", ".mp3": "audio/mpeg", ".svg": "image/svg+xml", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}.get(os.path.splitext(name)[1]) or mimetypes.guess_type(name)[0]
    return "data:%s;base64,%s" % (mime, base64.b64encode(raw).decode())

refs = sorted(set(re.findall(r'assets/[A-Za-z0-9_\-./]+\.(?:jpg|jpeg|png|svg|ttf|mp3)', src)))
out = src
for r in refs:
    out = out.replace(r, data_uri(r))
dest = os.path.join(here, "SALTON Website (single file).html")
open(dest, "w", encoding="utf-8").write(out)
print("embedded %d files -> %s (%.1f MB)" % (len(refs), os.path.basename(dest), len(out) / 1e6))
if len(sys.argv) > 1:   # optional: head plus the page, for publishing
    head = out[out.index("<head>") + 6: out.index("</head>")].strip()
    frag = out[out.index("<!--SITE-->") + 11: out.index("<!--/SITE-->")].strip()
    open(sys.argv[1], "w", encoding="utf-8").write(head + "\n" + frag + "\n")
