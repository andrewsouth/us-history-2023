"""Fetch the road routes (the rental van days, Days 4 to 12) from the public OSRM router into route.json.

Run from this folder:  python3 route.py
City days were on foot, the subway, or short drives, so they get no lines.
Points are (lat, lon).
"""
import json
import subprocess
import time

P = {
    "nyc": (40.7468, -73.9885), "hershey": (40.2881, -76.661), "gettysburg": (39.8193, -77.2319), "williamsburg": (37.2707, -76.7005),
    "yorktown": (37.2306, -76.5035), "jamestown": (37.2112, -76.7771), "richmond": (37.6729, -77.5352), "arlington": (38.8763, -77.0718),
    "dc": (38.8895, -77.0353), "valleyforge": (40.0965, -75.442), "rocky": (39.9651, -75.1793), "philly": (39.9496, -75.1503),
    "coney": (40.5749, -73.9787), "nyctemple": (40.7731, -73.9815),
}
# key: (stops in order, label)
SEG = {
    "d4": (["nyc", "hershey", "gettysburg", "williamsburg"], "Day 4: New York to Hershey, Gettysburg, and Williamsburg"),
    "d6": (["williamsburg", "yorktown", "jamestown", "williamsburg"], "Day 6: Yorktown and Jamestowne"),
    "d7": (["williamsburg", "richmond", "arlington"], "Day 7: Williamsburg to Richmond and Arlington"),
    "d10": (["dc", "valleyforge", "rocky"], "Day 10: Washington to Valley Forge and Philadelphia"),
    "d12": (["philly", "coney", "nyctemple"], "Day 12: Philadelphia to Coney Island and Manhattan"),
}
out = {}
for k, (seq, label) in SEG.items():
    co = ";".join(f"{P[s][1]},{P[s][0]}" for s in seq)
    url = f"https://router.project-osrm.org/route/v1/driving/{co}?overview=full&geometries=geojson"
    d = json.loads(subprocess.run(["curl", "-s", "-A", "trip-map-builder/1.0", url], capture_output=True, text=True, timeout=90).stdout)
    r = d["routes"][0]
    out[k] = {"label": label, "coords": [[round(x, 5), round(y, 5)] for x, y in r["geometry"]["coordinates"]],
              "km": round(r["distance"] / 1000), "hours": round(r["duration"] / 3600, 1),
              "legs": [round(l["distance"] / 1000) for l in r["legs"]]}
    print(k, out[k]["km"], "km", out[k]["hours"], "h", out[k]["legs"])
    time.sleep(1.2)
json.dump({"points": P, "routes": out}, open("route.json", "w"))
