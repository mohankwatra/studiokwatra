#!/usr/bin/env python3
"""Make the smaller copies of every picture and tell the site about them.

Run from the top of the repo after adding or replacing pictures:

    python3 tools/make-sizes.py

For each picture in images/ (not images/sizes/) it writes copies 600, 1200 and
1800 pixels wide to images/sizes/<width>/<same path>.webp, skipping any width
the picture is already narrower than, and a full-size copy, well compressed, to
images/sizes/full/. The site serves these copies; the originals stay as they
are, as the master files. For each photo (not drawings) it also makes a preview
20 pixels across, written into the page itself, which the site shows blurred
while the photo loads. Then it writes every picture's size into
the IMGDIM line of each index.html (and 404.html), so each photo slot on the
site downloads the smallest copy that still looks sharp on that screen.
Pictures it doesn't know about still work: they load at full size.
Needs Pillow (pip install pillow).
"""
import base64, io, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

WIDTHS = [600, 1200, 1800]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTS = ('.webp', '.png', '.jpg', '.jpeg')


def pictures():
    for d, _, files in os.walk(os.path.join(ROOT, 'images')):
        rel_d = os.path.relpath(d, ROOT).replace(os.sep, '/')
        if rel_d == 'images/sizes' or rel_d.startswith('images/sizes/'):
            continue
        for f in sorted(files):
            if f.lower().endswith(EXTS):
                yield rel_d + '/' + f


def sized_path(rel, w):
    return 'images/sizes/%s/%s.webp' % (w, os.path.splitext(rel[len('images/'):])[0])


def make(rel):
    src = os.path.join(ROOT, rel)
    with Image.open(src) as im:
        im.load()
        w, h = im.size
        drawing = '/drawings/' in rel or '/brand/' in rel   # logo panels stay crisp, with no blurred preview
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') and not drawing else 'RGB')
        made = 0
        lq = None
        if not drawing:
            t = im.convert('RGB')
            t.thumbnail((20, 20), Image.LANCZOS)
            buf = io.BytesIO()
            t.save(buf, 'WEBP', quality=50, method=6)
            lq = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
        for tw in [x for x in WIDTHS if x < w] + ['full']:
            out = os.path.join(ROOT, sized_path(rel, tw))
            if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
                continue
            os.makedirs(os.path.dirname(out), exist_ok=True)
            pic = im if tw == 'full' else im.resize((tw, round(h * tw / w)), Image.LANCZOS)
            pic.save(out, 'WEBP', quality=90 if drawing else 80, method=4)
            # if the original is already a smaller webp, serve it as it is
            if tw == 'full' and rel.lower().endswith('.webp') and os.path.getsize(out) >= os.path.getsize(src):
                with open(src, 'rb') as a, open(out, 'wb') as b:
                    b.write(a.read())
            made += 1
    return rel, ([w, h, lq] if lq else [w, h]), made


def main():
    rels = list(pictures())
    with ProcessPoolExecutor() as ex:
        res = list(ex.map(make, rels))
    dims = {rel: wh for rel, wh, _ in res}
    # drop copies whose original is gone
    keep = {os.path.join(ROOT, sized_path(r, w)) for r in dims for w in WIDTHS + ['full']}
    for d, _, files in os.walk(os.path.join(ROOT, 'images', 'sizes')):
        for f in files:
            p = os.path.join(d, f)
            if p not in keep:
                os.remove(p)
    line = 'const IMGDIM=' + json.dumps(dims, separators=(',', ':')) + ';'
    pages = [os.path.join(ROOT, 'index.html'), os.path.join(ROOT, '404.html')]
    pages += [os.path.join(ROOT, d, 'index.html') for d in sorted(os.listdir(ROOT))
              if os.path.isfile(os.path.join(ROOT, d, 'index.html'))]
    for p in pages:
        s = open(p, encoding='utf-8').read()
        s2, n = re.subn(r'const IMGDIM=\{.*?\};', lambda m: line, s, count=1)
        if n != 1:
            sys.exit('No IMGDIM line in ' + p)
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2)
    print('%d pictures, %d new copies, %d pages updated' % (len(dims), sum(m for _, _, m in res), len(pages)))


if __name__ == '__main__':
    main()
