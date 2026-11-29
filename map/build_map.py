"""Stitch the tiles into <map>-basemap.jpg and write <map>.svg for every map in maps.py.

Run from this folder after tiles.py and route.py:  python3 build_map.py
Places come from ../data/trip.json. Each region map (nyc, south, dc, philly) numbers its sights in the order the days visit them;
the numbers are saved to numbers.json so the island pages use the same ones.
Label positions: LABEL below, as place id -> (dx, dy, anchor). Anything not listed goes to the right.
"""
import glob
import json
import math

from PIL import Image, ImageEnhance

from maps import MAPS

trip = json.load(open("../data/trip.json"))
R = json.load(open("route.json"))
PLACES = {p["id"]: p for p in trip["places"]}
ISL = trip["islands"]

LABEL = {
    # New York
    "amnh": (-18, 8, "end"), "nyc-temple": (-18, 8, "end"), "times-square": (-18, 8, "end"), "rockefeller": (18, -10, "start"),
    # Virginia
    "busch": (0, 40, "middle"), "yorktown": (18, 8, "start"), "jamestown": (-18, 8, "end"), "wb-chapel": (-18, 8, "end"),
    # D.C.
    "archives": (18, 8, "start"), "natural-history": (18, 4, "start"), "american-history": (0, -30, "middle"),
    "washington-monument": (0, 40, "middle"), "korean": (-18, 8, "end"), "lincoln": (-18, 8, "end"), "vietnam": (-18, 8, "end"),
    "wwii": (0, -26, "middle"), "capitol": (-18, 8, "end"),
    # Philadelphia
    "liberty-bell": (-18, 0, "end"), "independence-hall": (18, 16, "start"),
}
SCALE = {"overview": "br", "dc": "br", "nyc": "tl"}  # scale bar corner; default bottom left
PIN = {"udvar": (0, 0.34), "coney": (0.77, 0.94)}  # off-map pins placed by hand, as fractions of the map's width and height
ROUTES = {
    "south": ["d4", "d6", "d7"],
    "overview": ["d4", "d6", "d7", "d10", "d12"],
}
ARROWS = "→↗↑↖←↙↓↘"


def offmap(lat, lon, W, E, S, N):
    """Where to pin a sight that is off this map, and how far away it is (miles from the map edge)."""
    clat, clon = min(max(lat, S), N), min(max(lon, W), E)
    dy, dx = (lat - clat) * 69.0, (lon - clon) * 69.0 * math.cos(math.radians(lat))
    mi = math.hypot(dx, dy)
    ang = math.degrees(math.atan2(dy, dx)) % 360
    return clat, clon, (round(mi / 5) * 5 if mi > 20 else max(1, round(mi))), ARROWS[int((ang + 22.5) // 45) % 8]


def numbering(island):
    order = []
    for d in trip["days"]:
        for pid in d["places"]:
            p = PLACES[pid]
            if p["island"] == island and p["kind"] == "sight" and pid not in order:
                order.append(pid)
    return {pid: i + 1 for i, pid in enumerate(order)}


def rdp(pts, eps):
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop(); (x1, y1), (x2, y2) = pts[a], pts[b]; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        best, bi = 0, -1
        for i in range(a + 1, b):
            d = abs(dy * (pts[i][0] - x1) - dx * (pts[i][1] - y1)) / L if L > 1e-6 else math.hypot(pts[i][0] - x1, pts[i][1] - y1)
            if d > best: best, bi = d, i
        if best > eps: keep[bi] = True; stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


STREETS = "Basemap: Esri, HERE, Garmin, © OpenStreetMap contributors"
ATTR = {k: (STREETS if MAPS[k]["base"] == "streets" else "Relief: Esri, USGS · Roads: © OpenStreetMap contributors") for k in MAPS}
HALO = 'paint-order="stroke" stroke="#f7f6f2" stroke-width="7" stroke-linejoin="round"'
numbers = {}

for name, m in MAPS.items():
    W, E, S, N = m["bbox"]; Z = m["zoom"]; OUT_W = m["width"]

    def tx(lon): return (lon + 180) / 360 * 2 ** Z * 256
    def ty(lat):
        r = math.radians(lat)
        return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** Z * 256

    X0, Y0 = tx(W), ty(N); CW, CH = tx(E) - X0, ty(S) - Y0
    K = OUT_W / CW; OUT_H = round(CH * K)

    def P(lat, lon): return ((tx(lon) - X0) * K, (ty(lat) - Y0) * K)
    def PP(pid): return P(PLACES[pid]["lat"], PLACES[pid]["lon"])

    def path(coords_lonlat, eps=0.8):
        pts = rdp([P(lat, lon) for lon, lat in coords_lonlat], eps)
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

    tiles = glob.glob(f"tiles/{name}/{Z}_*.jpg")
    key = lambda t: tuple(int(v) for v in t.split("/")[-1][:-4].split("_")[1:])
    xs = sorted({key(t)[0] for t in tiles}); ys = sorted({key(t)[1] for t in tiles})
    big = Image.new("RGB", ((xs[-1] - xs[0] + 1) * 256, (ys[-1] - ys[0] + 1) * 256))
    for t in tiles:
        x, y = key(t)
        big.paste(Image.open(t).convert("RGB"), ((x - xs[0]) * 256, (y - ys[0]) * 256))
    ox, oy = X0 - xs[0] * 256, Y0 - ys[0] * 256
    im = big.crop((round(ox), round(oy), round(ox + CW), round(oy + CH))).resize((OUT_W, OUT_H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.6); im = ImageEnhance.Brightness(im).enhance(1.04)
    im.save(f"{name}-basemap.jpg", quality=72, optimize=True, progressive=True)

    s = OUT_W / 1400
    o = [f'<svg viewBox="0 0 {OUT_W} {OUT_H}" xmlns="http://www.w3.org/2000/svg" font-family="Arial,Helvetica,sans-serif">',
         f'<image href="{{{{basemap:{name}}}}}" x="0" y="0" width="{OUT_W}" height="{OUT_H}"/>']

    def dotted(pts, color="#18263a", w=3.6):
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{8 * s:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>')
        o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w * s:.1f}" stroke-dasharray="{2 * s:.0f} {9 * s:.0f}" stroke-linecap="round" stroke-linejoin="round"/>')

    for k in ROUTES.get(name, []):
        d = path(R["routes"][k]["coords"])
        o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{8 * s:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>')
        o.append(f'<path d="{d}" fill="none" stroke="#9b3b2e" stroke-width="{4.6 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    if name in ("west", "overview"):
        for t in trip["trains"]:
            dotted([PP(p) for p in t["stops"]], "#18263a", 3.6)

    if name == "overview":
        hubs = [("hotel-nyc", "New York City", "Days 1–3 and 12", -18, -24, "end"),
                ("hershey", "Hershey", "Day 4", 18, -8, "start"),
                ("gettysburg", "Gettysburg", "Day 4", -18, -8, "end"),
                ("valley-forge", "Valley Forge", "Day 10", -16, -22, "end"),
                ("liberty-bell", "Philadelphia", "Days 10–11", 18, 26, "start"),
                ("lincoln", "Washington, D.C.", "Days 7–9", -18, 8, "end"),
                ("richmond", "Richmond", "Day 7", -18, 8, "end"),
                ("williamsburg", "Williamsburg", "Days 4–7", -18, 26, "end")]
        for pid, label, sub, dx, dy, anc in hubs:
            x, y = PP(pid); c = ISL[PLACES[pid]["island"]]["color"]
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{c}" stroke="#fff" stroke-width="3"/>')
            o.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-family="Georgia,serif" font-size="27" fill="#18263a" {HALO}>{label}</text>')
            o.append(f'<text x="{x + dx:.1f}" y="{y + dy + 23:.1f}" text-anchor="{anc}" font-family="Georgia,serif" font-style="italic" font-size="19" fill="#8a6a2e" {HALO}>{sub}</text>')
        for lat, lon, lab in [(37.75, -76.2, "Chesapeake Bay"), (38.0, -74.4, "Atlantic Ocean")]:
            x, y = P(lat, lon)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="22" font-style="italic" letter-spacing="3" fill="#4d6a86" opacity=".85">{lab}</text>')
        for lat, lon, lab in [(40.75, -77.4, "PENNSYLVANIA"), (38.35, -78.0, "VIRGINIA"), (39.2, -77.9, "MARYLAND"), (39.55, -74.75, "NEW JERSEY")]:
            x, y = P(lat, lon)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="17" letter-spacing="4" fill="#3b4452" opacity=".6">{lab}</text>')
    else:
        nums = numbering(name); numbers[name] = nums
        inside = [p for p in trip["places"] if W <= p["lon"] <= E and S <= p["lat"] <= N and p["island"] == name]
        badges, labels = [], []
        for p in inside:
            x, y = P(p["lat"], p["lon"]); pid = p["id"]
            dx, dy, anc = LABEL.get(pid, (16, 8, "start"))
            if pid in nums:
                badges.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="#18263a" stroke="#fff" stroke-width="3"/>'
                              f'<text x="{x:.1f}" y="{y + 7:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="19" fill="#fff">{nums[pid]}</text>')
                size, font, fill = 24, "Georgia,serif", "#18263a"
                dx += 6 if dx > 0 else (-6 if dx < 0 else 0)
            elif p["kind"] == "lodging":
                badges.append(f'<path d="M{x - 11:.1f},{y + 9:.1f} V{y - 2:.1f} L{x:.1f},{y - 12:.1f} L{x + 11:.1f},{y - 2:.1f} V{y + 9:.1f} Z" fill="{ISL[name]["color"]}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>')
                size, font, fill = 21, "Arial,Helvetica,sans-serif", "#2b2f35"
            elif p["kind"] == "peak":
                badges.append(f'<path d="M{x - 10:.1f},{y + 8:.1f} L{x:.1f},{y - 10:.1f} L{x + 10:.1f},{y + 8:.1f} Z" fill="#fff" stroke="#3b4452" stroke-width="2.5" stroke-linejoin="round"/>')
                size, font, fill = 19, "Georgia,serif", "#3b4452"
            else:
                badges.append(f'<rect x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" fill="#3b4452" stroke="#fff" stroke-width="2.5" transform="rotate(45 {x:.1f} {y:.1f})"/>')
                size, font, fill = 18, "Arial,Helvetica,sans-serif", "#3b4452"
            labels.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-family="{font}" font-size="{size}" fill="{fill}" {HALO}>{p["short"]}</text>')
        for pid in nums:
            p = PLACES[pid]
            if W <= p["lon"] <= E and S <= p["lat"] <= N:
                continue
            clat, clon, mi, arrow = offmap(p["lat"], p["lon"], W, E, S, N)
            x, y = P(clat, clon)
            x, y = min(max(x, 30), OUT_W - 30), min(max(y, 30), OUT_H - 30)
            if pid in PIN:
                x, y = max(30, PIN[pid][0] * OUT_W), PIN[pid][1] * OUT_H
            right = x < OUT_W * 0.6
            badges.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="#18263a" stroke="#fff" stroke-width="3" stroke-dasharray="4 3"/>'
                          f'<text x="{x:.1f}" y="{y + 7:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="19" fill="#fff">{nums[pid]}</text>')
            dx, dy, anc = LABEL.get(pid, (24 if right else -24, 8, "start" if right else "end"))
            labels.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-family="Georgia,serif" font-size="22" fill="#18263a" {HALO}>'
                          f'{arrow} {p["short"]} <tspan font-style="italic" fill="#8a6a2e">{mi} mi</tspan></text>')
        o += labels + badges

    mi = {"overview": 50, "nyc": 1, "south": 10, "dc": 0.5, "philly": 0.5}[name]
    lat0 = (S + N) / 2
    bar = abs(P(lat0, W)[0] - P(lat0, W + mi * 1.609 / (111.32 * math.cos(math.radians(lat0))))[0])
    corner = SCALE.get(name, "bl")
    sx = OUT_W - 64 - bar if corner[1] == "r" else 64
    sy = 60 if corner[0] == "t" else OUT_H - 50
    ax = OUT_W - 56
    o.append(f'<g transform="translate({ax} 70)" fill="#18263a"><path d="M0,-28 L11,10 L0,3 L-11,10 Z"/><text y="36" text-anchor="middle" font-size="20" font-family="Georgia,serif">N</text></g>')
    o.append(f'<g font-size="17" fill="#2b2f35"><rect x="{sx - 14:.0f}" y="{sy - 34}" width="{bar + 28:.0f}" height="50" rx="5" fill="#f7f6f2" fill-opacity=".85"/>'
             f'<line x1="{sx:.1f}" y1="{sy}" x2="{sx + bar:.1f}" y2="{sy}" stroke="#2b2f35" stroke-width="3"/>'
             f'<line x1="{sx:.1f}" y1="{sy - 7}" x2="{sx:.1f}" y2="{sy + 7}" stroke="#2b2f35" stroke-width="3"/>'
             f'<line x1="{sx + bar:.1f}" y1="{sy - 7}" x2="{sx + bar:.1f}" y2="{sy + 7}" stroke="#2b2f35" stroke-width="3"/>'
             f'<text x="{sx:.1f}" y="{sy - 12}">0</text><text x="{sx + bar:.1f}" y="{sy - 12}" text-anchor="end">{mi:g} mi</text></g>')
    o.append(f'<text x="{OUT_W - 12}" text-anchor="end" y="{OUT_H - 12}" font-size="14" fill="#4a4f57" {HALO}>{ATTR[name]}</text>')
    o.append("</svg>")
    open(f"{name}.svg", "w").write("\n".join(o))
    print(name, OUT_W, "x", OUT_H, f"{len(chr(10).join(o)) // 1024} KB")

json.dump(numbers, open("numbers.json", "w"), indent=1)
