"""Shared settings for the maps: the whole loop, and one map for each region page.

bbox is (west, east, south, north) in degrees. zoom is the tile zoom level. base is the Esri tile service.
The city maps (New York, D.C., Philadelphia) use Esri's light gray street basemap; Virginia and the overview use shaded relief.
A region's sights outside its map's box (Coney Island, Hershey and Gettysburg, Udvar-Hazy and the D.C. Temple, Valley Forge)
are drawn as numbered pointers at the map edge with the distance.
"""
BASES = {"relief": "World_Shaded_Relief", "streets": "Canvas/World_Light_Gray_Base"}

MAPS = {
    "overview": {"bbox": (-78.3, -73.3, 36.95, 41.0), "zoom": 9, "base": "relief", "width": 1100},
    "nyc": {"bbox": (-74.052, -73.955, 40.684, 40.786), "zoom": 15, "base": "streets", "width": 1100},
    "south": {"bbox": (-77.62, -76.30, 37.10, 37.72), "zoom": 10, "base": "relief", "width": 1400},
    "dc": {"bbox": (-77.082, -77.003, 38.872, 38.903), "zoom": 15, "base": "streets", "width": 1300},
    "philly": {"bbox": (-75.188, -75.140, 39.928, 39.968), "zoom": 16, "base": "streets", "width": 1100},
}
