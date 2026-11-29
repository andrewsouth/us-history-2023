# US History Road Trip 2023

The South family's US History road trip (June 5 to 16, 2023), rebuilt as a small website from the family blog. Tour page, New York City, Gettysburg and Virginia, Washington D.C., Valley Forge and Philadelphia, and a journal that links every original post and Christian's trip video.

```bash
python3 build.py                  # rebuild the pages from src/ and data/trip.json
python3 build.py photos           # fetch any new photo picks from the blog
python3 build.py maps              # redraw the maps (then python3 build.py)
```

Built with trip-kit, the shared engine in the private `travel` repo (`../travel/trip-kit`); this repo's own settings are in `trip-settings.py`.
