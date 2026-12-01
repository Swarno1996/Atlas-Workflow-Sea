"""The chart of the sea: every business function an island, sized by how many working
workflows it holds; the GTM islands sit inside one depth line. Run: python sea.py index.json out.svg"""
import json
import math
import sys
from collections import Counter

from inkkit import INK, RED, PAPER, Rand, frame, jitter_line, paper, path_d, rect_pts, stroke, svg, text

W, H = 1800, 1000
WATER = "#2f4f5f"
rows = json.load(open(sys.argv[1]))
count = Counter(r["function"] for r in rows)
NAMES = {"sales": "Sales", "marketing": "Marketing", "customer-success": "Customer Success", "revops": "RevOps", "research": "Research",
         "product": "Product", "operations": "Operations", "engineering": "Engineering", "ai-building-blocks": "AI Building Blocks",
         "productivity": "Productivity"}
PLACE = {"sales": (1180, 420), "marketing": (1450, 330), "customer-success": (1460, 650), "revops": (1190, 690), "research": (1010, 290),
         "product": (690, 560), "operations": (430, 400), "engineering": (430, 720), "ai-building-blocks": (740, 800), "productivity": (1040, 790)}
GTM = {"sales", "marketing", "customer-success", "revops", "research"}
out = [paper(W, H, seed=41)]


def line(pts, w, seed, color=INK, amp=1.0, taper=0.2, opacity=1.0):
    return stroke(jitter_line(pts, amp, seed), w, seed, color=color, taper=taper, opacity=opacity)


# sea hatching
r = Rand("swell")
for k in range(260):
    x, y = r.uni(80, W - 80), r.uni(80, H - 80)
    if min(math.hypot(x - px, y - py) for px, py in PLACE.values()) < 95:
        continue
    if 70 < x < 820 and 60 < y < 230:
        continue
    out.append(line([(x, y), (x + 9, y - 3), (x + 18, y), (x + 27, y - 3)], 0.9, f"sw{k}", color=WATER, amp=0.3, opacity=0.45))

# GTM depth line
gtm_ring = []
cx, cy = 1235, 485
for t in range(73):
    a = 2 * math.pi * t / 72
    rr = 370 + 22 * math.sin(3 * a) + 12 * math.cos(5 * a)
    gtm_ring.append((cx + rr * 1.0 * math.cos(a), cy + rr * 0.74 * math.sin(a)))
segs = [gtm_ring[i:i + 3] for i in range(0, len(gtm_ring) - 2, 4)]
for i, s in enumerate(segs):
    out.append(line(s, 1.6, f"gr{i}", color=RED, amp=0.6, taper=0.4, opacity=0.8))
out.append(text(cx + 300, cy - 300, "GTM waters", "italic", 24, RED, "middle"))

# islands
for fn, (x, y) in PLACE.items():
    n = count.get(fn, 0)
    rad = 26 + 10 * math.sqrt(n)
    rnd = Rand(f"isle{fn}")
    pts = []
    for t in range(41):
        a = 2 * math.pi * t / 40
        rr = rad * (1 + 0.12 * math.sin(2 * a + rnd.uni(0, 3)) + 0.05 * math.sin(5 * a + rnd.uni(0, 2)))
        pts.append((x + rr * math.cos(a), y + rr * 0.72 * math.sin(a)))
    out.append('<path d="%s" fill="%s"/>' % (path_d(pts, True), "#e7dcc2" if fn in GTM else "#ece4d0"))
    out.append(line(pts, 2.2, f"coast{fn}", amp=0.35, taper=0))
    # contour inside
    inner = [(x + 0.6 * (px - x), y + 0.6 * (py - y)) for px, py in pts]
    out.append(line(inner, 0.9, f"cont{fn}", amp=0.6, taper=0, opacity=0.5))
    big = rad * 2 > len(NAMES[fn]) * 15 + 20
    ly = y + 6 if big else y + rad * 0.72 + 30
    out.append(text(x, ly, NAMES[fn], "sc", 22 if n > 20 else 19, INK, "middle", spacing=1.2))
    out.append(text(x, (y + rad * 0.72 + 30) if big else ly + 24, f"{n} workflows" if n != 1 else "1 workflow", "italic", 18, RED if fn in GTM else INK, "middle"))

# cartouche
x0, y0, w0, h0 = 80, 70, 720, 150
out.append('<path d="%s" fill="%s" fill-opacity="0.94"/>' % (path_d(rect_pts(x0, y0, w0, h0), True), PAPER))
out.append(stroke(jitter_line(rect_pts(x0, y0, w0, h0), 1, "cart"), 2.4, "cart", taper=0))
out.append(text(x0 + 28, y0 + 62, "ATLAS WORKFLOW SEA", "sc", 46, INK, "start", spacing=5))
n8n = sum(1 for r in rows if r["tool"] == "n8n" and r["path"])
out.append(text(x0 + 28, y0 + 104, f"a chart of {n8n} n8n workflows that import and pass the linter,", "italic", 21, INK, "start"))
out.append(text(x0 + 28, y0 + 130, "every island a business function", "italic", 21, INK, "start"))

out.append(frame(W, H, 32, "seaframe", bars=False))
out.append(text(W - 66, H - 56, "drawn for Claude, 2026", "italic", 17, INK, "end", opacity=0.7))
open(sys.argv[2], "w").write(svg(W, H, "\n".join(out)))
