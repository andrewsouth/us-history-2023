"""Download the chosen photos from the family blog into images/<name>.jpg (max 1600 px wide).

Run from the repo root:  python3 tools/photos.py
PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
photos in the order they appear in the post). To swap a photo, change its pair, move the old JPEG to the Trash, and rerun.
python3 here has no HTTPS certificates set up, so this fetches through curl.
"""
import io
import json
import pathlib
import re
import subprocess

from PIL import Image, ImageOps

here = pathlib.Path(__file__).resolve().parent.parent
posts = json.loads((here / "data" / "blog-posts.json").read_text())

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

credits = []
for name, (pi, ii) in PICKS.items():
    post = posts[pi]
    url = re.sub(r"/(s\d+(-h)?|w\d+-h\d+)/", "/s1600/", post["images"][ii])
    out = here / "images" / f"{name}.jpg"
    credits.append({"name": name, "post": post["title"], "url": post["url"]})
    if out.exists():
        continue
    raw = subprocess.run(["curl", "-s", "-f", "-L", url], capture_output=True, check=True).stdout
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    im.thumbnail((1600, 1600))
    im.save(out, quality=78, optimize=True, progressive=True)
    print(name, im.size, f"{out.stat().st_size // 1024} KB")
(here / "images" / "credits.json").write_text(json.dumps(credits, indent=1))
