"""Settings for the US History Road Trip 2023 site, built with trip-kit (../travel/trip-kit).

Everything here is about this trip; the code that builds the pages, photos, and maps is shared in trip-kit.
Run from this folder:  python3 build.py   (see build.py for the other steps).
"""

# ---- Site
SITE = "https://andrewsouth.github.io/us-history-2023/"
DESC = "The South family's US History road trip, June 2023: New York City, Gettysburg, Williamsburg, Jamestown, Yorktown, Washington D.C., Valley Forge, and Philadelphia."
BRAND = "US History Trip 2023"
OG_IMAGE = "lincoln.jpg"      # social-preview photo, in images/

PAGES = [("index.html", "Tour"), ("nyc.html", "New York"), ("south.html", "Gettysburg and Virginia"), ("dc.html", "Washington"),
         ("philly.html", "Philadelphia"), ("journal.html", "Journal")]
REGION_PAGES = {"nyc": "nyc.html", "south": "south.html", "dc": "dc.html", "philly": "philly.html"}
TITLE_PREFIX = "US History Trip - "       # trimmed from blog post titles

# ---- Photos
# PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
# photos in the order they appear in the post). To swap a photo, change its pair, move the old JPEG to the Trash,
# and run  python3 build.py photos
PICKS = {
    # Day 1 Fly to New York
    "setoff": (1, 2), "denver": (1, 7), "subway": (1, 19), "hotelview": (1, 26), "nightview": (1, 25),
    # Day 2 Midtown, Central Park, Broadway
    "amnh": (2, 1), "bowbridge": (2, 9), "ellens": (2, 48), "timessq": (2, 53),
    "nypl": (2, 58), "rock": (2, 68), "msg": (2, 69), "brooklyn": (2, 75), 
    # Day 3 9/11 Memorial, Lady Liberty, Ellis Island, MJ
    "oculus": (3, 1), "memorial": (3, 7), "court": (3, 18), "wallst": (3, 22), "trinity": (3, 25),
    "ferry": (3, 30), "liberty": (3, 34), "ellis": (3, 46), "tacos": (3, 53),
    "grandcentral": (3, 57), "mj": (3, 84),
    # Day 4 Hershey and Gettysburg
    "van": (4, 1), "notebooks": (4, 2), "hershey": (4, 6), "gettysburg": (4, 20), "devilsden": (4, 26),
    "cemetery": (4, 30), "soldiers": (4, 37),
    # Day 5 Busch Gardens
    "busch": (5, 0), "ship": (5, 7), "gardens": (5, 8), "buschcrew": (5, 43),
    # Day 6 Williamsburg, Yorktown, Jamestown
    "randolph": (6, 2), "wbcapitol": (6, 5), "palace": (6, 8), "moore": (6, 18),
    "victory": (6, 20), "tercent": (6, 22), "dig": (6, 31), "smith": (6, 38), 
    # Day 7 Church, Richmond, Arlington
    "wbchurch": (7, 0), "richmond": (7, 9), "siblings": (7, 13), "arlington": (7, 16), "unknowns": (7, 21), "guard": (7, 22),
    "jfk": (7, 27),
    # Day 8 Museums and memorials
    "hunt": (8, 0), "hope": (8, 2), "amhistory": (8, 17), "slippers": (8, 25), 
    "wwii": (8, 47), "stars": (8, 52), "vietnam": (8, 54), "lincoln": (8, 55), "groupphone": (8, 59), "korean": (8, 61),
    "washmon": (8, 63), "viewwh": (8, 67), "astrofood": (8, 71), "wright": (8, 82),
    # Day 9 Udvar-Hazy, Ford's Theatre, Archives, memorials, temple
    "udvar": (9, 0), "udvar2": (9, 3), "fords": (9, 22), "box7": (9, 31), "petersen": (9, 32), "whitehouse": (9, 35),
    "archives": (9, 45), "jefferson": (9, 49), "fdr": (9, 57), "mlk": (9, 63), 
    "dctemple": (9, 72), "piano": (9, 80),
    # Day 10 Valley Forge and Rocky
    "lunchbag": (10, 2), "huts": (10, 8), "arch": (10, 14), "hq": (10, 19), 
    "rocky": (10, 33), "steps": (10, 37), "phltemple": (10, 40),
    # Day 11 Philadelphia
    "market": (11, 12), "piggy": (11, 18), "bell": (11, 25), "franklin": (11, 32), "indhall": (11, 54),
    "assembly": (11, 47), "chair": (11, 48), "unknownphl": (11, 59), "cheesesteak": (11, 62), "fairy": (11, 66),
    # Day 12 Coney Island and home
    "coney": (12, 0), "nathans": (12, 8), "nytemple": (12, 10), "katz": (12, 18), 
    "home": (12, 30),
}

# Photo for each numbered stop
STOP_PHOTO = {"amnh": "amnh", "central-park": "bowbridge", "rockefeller": "rock", "times-square": "timessq", "nypl": "nypl", "msg": "msg",
              "brooklyn-bridge": "brooklyn", "memorial-911": "memorial", "court": "court", "wall-street": "trinity", "liberty": "liberty",
              "ellis": "ellis", "chelsea": "tacos", "coney": "coney", "nyc-temple": "nytemple", "katz": "katz",
              "hershey": "hershey", "gettysburg": "cemetery", "busch": "buschcrew", "williamsburg": "palace", "yorktown": "victory",
              "jamestown": "smith", "wb-chapel": "wbchurch", "richmond": "richmond",
              "arlington": "unknowns", "natural-history": "hope", "american-history": "amhistory", "wwii": "wwii", "vietnam": "vietnam",
              "lincoln": "groupphone", "korean": "korean", "washington-monument": "viewwh", "air-space": "astrofood", "udvar": "udvar2",
              "fords": "petersen", "white-house": "whitehouse", "archives": "archives", "jefferson": "jefferson", "fdr": "fdr", "mlk": "mlk",
              "dc-temple": "piano",
              "valley-forge": "arch", "rocky": "rocky", "phl-temple": "phltemple", "reading": "market", "franklin": "franklin",
              "liberty-bell": "bell", "independence-hall": "chair", "washington-square": "unknownphl", "cheesesteaks": "fairy"}

# ---- Maps
# The city maps (New York, D.C., Philadelphia) use Esri's light gray street basemap; Virginia and the overview use
# shaded relief. A region's sights outside its map's box (Coney Island, Hershey and Gettysburg, Udvar-Hazy and the
# D.C. Temple, Valley Forge) are drawn as numbered pointers at the map edge with the distance.
# bbox is (west, east, south, north); scale is the scale-bar length in miles. See trip-kit/tripkit/maps.py for all keys.
MAPS = {
    "overview": {"bbox": (-78.3, -73.3, 36.95, 41.0), "zoom": 9, "base": "relief", "width": 1100, "scale": 50,
                 "scale_corner": "br", "routes": ["d4", "d6", "d7", "d10", "d12"],
                 "hubs": [("hotel-nyc", "New York City", "Days 1–3 and 12", -18, -24, "end"),
                          ("hershey", "Hershey", "Day 4", 18, -8, "start"),
                          ("gettysburg", "Gettysburg", "Day 4", -18, -8, "end"),
                          ("valley-forge", "Valley Forge", "Day 10", -16, -22, "end"),
                          ("liberty-bell", "Philadelphia", "Days 10–11", 18, 26, "start"),
                          ("lincoln", "Washington, D.C.", "Days 7–9", -18, 8, "end"),
                          ("richmond", "Richmond", "Day 7", -18, 8, "end"),
                          ("williamsburg", "Williamsburg", "Days 4–7", -18, 26, "end")]},
    "nyc": {"bbox": (-74.052, -73.955, 40.684, 40.786), "zoom": 15, "base": "streets", "width": 1100, "scale": 1, "scale_corner": "tl"},
    "south": {"bbox": (-77.62, -76.30, 37.10, 37.72), "zoom": 10, "base": "relief", "width": 1400, "scale": 10,
              "routes": ["d4", "d6", "d7"]},
    "dc": {"bbox": (-77.082, -77.003, 38.872, 38.903), "zoom": 15, "base": "streets", "width": 1300, "scale": 0.5, "scale_corner": "br"},
    "philly": {"bbox": (-75.188, -75.140, 39.928, 39.968), "zoom": 16, "base": "streets", "width": 1100, "scale": 0.5},
}
OVERVIEW_LABELS = [
    ('font-size="22" font-style="italic" letter-spacing="3" fill="#4d6a86" opacity=".85"',
     [(37.75, -76.2, "Chesapeake Bay"), (38.0, -74.4, "Atlantic Ocean")]),
    ('font-size="17" letter-spacing="4" fill="#3b4452" opacity=".6"',
     [(40.75, -77.4, "PENNSYLVANIA"), (38.35, -78.0, "VIRGINIA"), (39.2, -77.9, "MARYLAND"), (39.55, -74.75, "NEW JERSEY")]),
]
SCALE_BAR = {"km_per_unit": 1.609, "label": "{:g} mi", "margin": 64, "corner": "bl"}
ATTRIBUTION_SIDE = "right"
OFFMAP_PINS = True
PIN = {"udvar": (0, 0.34), "coney": (0.77, 0.94)}

# Label positions: place id -> (dx, dy, anchor). Anything not listed goes to the right.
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

# ---- Routes (python3 build.py routes): the rental van days, Days 4 to 12, from the public OSRM router.
# City days were on foot, the subway, or short drives, so they get no lines. Points are (lat, lon).
ROUTE_POINTS = {
    "nyc": (40.7468, -73.9885), "hershey": (40.2881, -76.661), "gettysburg": (39.8193, -77.2319), "williamsburg": (37.2707, -76.7005),
    "yorktown": (37.2306, -76.5035), "jamestown": (37.2112, -76.7771), "richmond": (37.6729, -77.5352), "arlington": (38.8763, -77.0718),
    "dc": (38.8895, -77.0353), "valleyforge": (40.0965, -75.442), "rocky": (39.9651, -75.1793), "philly": (39.9496, -75.1503),
    "coney": (40.5749, -73.9787), "nyctemple": (40.7731, -73.9815),
}
# key: (stops in order, label)
ROUTE_SEGMENTS = {
    "d4": (["nyc", "hershey", "gettysburg", "williamsburg"], "Day 4: New York to Hershey, Gettysburg, and Williamsburg"),
    "d6": (["williamsburg", "yorktown", "jamestown", "williamsburg"], "Day 6: Yorktown and Jamestowne"),
    "d7": (["williamsburg", "richmond", "arlington"], "Day 7: Williamsburg to Richmond and Arlington"),
    "d10": (["dc", "valleyforge", "rocky"], "Day 10: Washington to Valley Forge and Philadelphia"),
    "d12": (["philly", "coney", "nyctemple"], "Day 12: Philadelphia to Coney Island and Manhattan"),
}
