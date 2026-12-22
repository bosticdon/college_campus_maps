# SEC campus maps: how to build one school

Repo: `bosticdon/college_campus_maps` (PUBLIC again since 2026-12-22, behind the Google sign-in; every push goes live on GitHub Pages).
Owner: Don Bostic. One school per run. Missouri (`tools/example_missouri/`) is the newest worked example (Mississippi State in `tools/example_msstate/`) (Ole Miss in `tools/example_olemiss/`): copy it and adapt.

## Status

| School | Folder | Status |
|---|---|---|
| UGA, Alabama, Arkansas, Auburn, Florida, Kentucky, LSU | schools/... | done |
| Ole Miss | schools/olemiss | done 2026-12-21 |
| Mississippi State | schools/msstate | done 2026-12-21 |
| Missouri | schools/missouri | done 2026-12-22 |
| Oklahoma | schools/oklahoma | done 2026-12-22 |
| South Carolina | schools/southcarolina | todo |
| Tennessee | schools/tennessee | todo |
| Texas | schools/texas | todo |
| Texas A&M | schools/texasam | todo |
| Vanderbilt | schools/vanderbilt | todo |

Build them in this order. Update this table (and add a dated line to the log at the bottom) in the same commit as each school.

## Rules

- `add_gate.py` skips `tools/`; never add the gate line to the templates there.
- Never change the repo's visibility and never share a preview. Pushing to main is fine: it goes live behind the sign-in.
- Leave out photos that show credentials (Wi-Fi passwords, logins), photos whose main subject is a person, and irrelevant photos.
- Every page carries `assets/gate.js` (Google sign-in limited to hawkeyeinnovations.com). Run `python3 /home/claude/scripts/add_gate.py /home/claude/college_campus_maps` before every commit.
- Commit as `git -c user.name="Don Bostic" -c user.email=bosticdon@users.noreply.github.com commit`, with a `Co-Authored-By: Claude <noreply@anthropic.com>` trailer. Push with `git -c push.negotiate=true push -q origin main`.
- After each school, create a private preview artifact of the map (see step 9) and add its link to the log below.

## Steps

0. **Setup.** Clone the repo to `/home/claude/college_campus_maps`, run `sh tools/setup.sh`. Copy `tools/example_olemiss` to `/home/claude/<sch>/` and rename the make/build/install scripts. Replace every `/home/claude/olm/` and `site_olm` path inside them.
1. **Photos (Google Drive connector).** The school's Drive folder is named after the school (for example "Ole Miss (Mississippi)") with subfolders such as Install Photos, Site Survey Info Collection and Summer '25 Site Visit Photos. List all files into `list.json`, pick about 30 to 50 useful hardware photos (cameras, switches, junction boxes, racks, replay room, ways in) into `pick.json`. Download each with `download_file_content` and `_save_result_to_file`; blobs land in `/tmp/claude-tool-results/<session>/mcp-Google_Drive-blob-*`. Match blobs to files by size (watch for same-size duplicates), copy to `raw/<id>.jpg` (HEIC: `scripts/heic2jpg.py`). Read GPS with `python3 -I /home/claude/scripts/gps.py <file>` into `gps.json`.
2. **Venues.** Find the basketball, volleyball, baseball, softball and soccer venues, plus the football stadium (landmark only), with web search and Nominatim (run fetch in the browser pane). The replay room and capture rack are placed by the median GPS of the rack/replay photos. Check whether any venue is new: Google Earth imagery can be years old (Ole Miss softball moved in 2025, so Esri World Imagery was used for it).
3. **Map data (OSM).** Overpass is often down: use `https://api.openstreetmap.org/api/0.6/map.json?bbox=w,s,e,n` in 4x4 tiles, run with javascript in the browser pane on the bosticdon.github.io or github.com origin. Line format `K|meta|name|lon,lat lon,lat ...` with K = B (building;levels;height;min_height), H (highway type), L (leisure;sport;surface), P (parking), W (water). Bbox about 2.5 x 1.7 km around the venues. Commit it as `data/<sch>-osm.txt` through the GitHub upload page: gzip+base64 the text into the hash of `https://github.com/bosticdon/college_campus_maps/upload/main/data#...`, decode it in that page, attach it to `input[type=file]` with a DataTransfer, set the commit message, click "Commit changes". Then `git fetch origin main && git merge --ff-only FETCH_HEAD` (there is no origin/main ref; use FETCH_HEAD).
4. **Aerial mosaic (Google Earth in the browser pane).** `resize_window` 800x600, then tiles at `https://earth.google.com/web/@lat,lon,10a,1800d,35y,0h,0t,0r`. First load: close the promo at (603,68). The "Unable to reach Google Earth servers" toast: take a 0.1-scale screenshot, click (578,492), wait 1 s, take a full-size screenshot (that file is the tile). Measure the real m/px from neighbouring-tile overlap with SIFT (it was 1.75 at Ole Miss latitude, 1.89 at LSU). Edit `ge/mosaic.py` (LAT0/LON0, tile centres, BB, N), run it, check `ov.jpg`, then `export.py`. Close-ups of each venue at 500d (about 0.38 to 0.52 m/px), aligned with `ge/align.py` into `IMG(lat, lon, scale, ox, oz)`. Reset the pane with preset "desktop" when done.
5. **Map scripts.** `data.py` (LAT0/LON0, bbox, landmarks, TAG letters for the arenas' OSM footprints), `helpers.js` (ARENAS list, school seat colours), `venues.js` (one block per venue: arena(), tracedField(), diamond(), standAuto(), soccer pitch, rack pin), `make_<sch>.py` (VENUES list with intros and visit facts, label/zoom tables, start-here text, overview camera), `photos.py` (captions), `build_<sch>.py`.
6. **Test.** Serve `/home/claude/site_<sch>` with `python3 -m http.server`, run `scripts/test_map.py` (Playwright, swiftshader flags; `__select(id)` then wait 13 s). Look at the overview and every venue screenshot; fix anything floating, misplaced or clipped. No page errors.
7. **Install.** `install_<sch>.py` copies to `schools/<sch>/` and adds the volleyball training-game card (copied from schools/kentucky) to the volleyball venue. Then `add_gate.py`. Test with `scripts/test_installed.py` (it sets the sign-in bypass in localStorage).
8. **Landing page.** Add the school's SCHOOLS entry in `scripts/landing.src.html` (live:true, img, venues), write `scripts/photos_<xx>.json`, add the `{{PHOTOS_XX}}` placeholder and its replace in `build_landing.py`, crop `preview.jpg` (1440x900 overview screenshot cropped to 240,37,1440,900). Run `build_landing.py`, then `add_gate.py`. Add a README line. Copy the changed `scripts/` files back into `tools/scripts/`.
9. **Commit, push, preview.** Commit and push. Then make a private preview: copy the school's index.html with the gate.js line removed and TG_URL set to `training/volleyball-tg/index.html`, plus `g/`, `p/` and `training/volleyball-tg/index.html`, and publish them with the claude-artifacts publish_files tool (new artifact, private). Add the link to the log.

## Log

- 2026-12-21: Ole Miss built and pushed (commit 37ae7d1). Preview: https://claude.ai/artifact/BsRRVTUgMZY2anpA1g6CGJ . Repo made private the same day; client ID added to assets/gate.js on 2026-12-22 (Don's personal Google Cloud project "sec-campus-maps", External, published).
- 2026-12-21: Mississippi State built (Newell-Grissom volleyball, Humphrey Coliseum basketball + replay/rack room, Dudy Noble Field, Nusz Park, MSU Soccer Field; Davis Wade landmark). 38 photos, 20 by GPS; the volleyball photos have no GPS and are pinned at Newell-Grissom. Preview: https://claude.ai/artifact/EiRHJaBJtMgqRnpEk1Kpsu . Left out: photos with people as the main subject (Soccer RRA Area, BB Switch, Rack Room Full). Tips: the bosticdon.github.io origin now 404s (repo private), so run OSM fetches on https://api.openstreetmap.org/api/0.6/capabilities.json and Nominatim on https://nominatim.openstreetmap.org/ui/search.html (same-origin fetch). Create site_<sch>/g before export.py. Google Earth showed no promo or toast this time.
- 2026-12-22: Missouri built (Hearnes Center volleyball, Mizzou Arena basketball + replay room 38 and capture rack in the Main Telephone/Data room, Taylor Stadium baseball, Mizzou Softball Stadium, Audrey J. Walton Stadium soccer; Faurot Field/Memorial Stadium landmark). 34 photos, 14 by GPS (2023 site-survey shots); the Install Photos have no EXIF and are pinned at their venue. Preview: https://claude.ai/artifact/8PZ4HrQcoVfycTTM2sW8Dp . Left out: AT&T demarc photo (carrier circuit IDs and a management IP), Main Switch 3 (building patch rack with an IP label), and survey shots with no clear hardware. Drive folder: "Missouri" (1c5Kn2Gu...) with Install Photos and Site Survey Info Collection; ignore the "MIZ - Missouri Stadium" football folder. Google Earth imagery predates the 2026 Memorial Stadium north end-zone build and the 2026 Walton pitch resurfacing. Tips: scale 1.675 m/px at 1800d and 0.306 m/px at 500d at this latitude; GE showed no promo or toast. The volleyball install folder has no camera positions, so Hearnes uses the default pylon/net camera set.
- 2026-12-22: Repo made public again and GitHub Pages turned back on (main / root). Sign-in uses Don's personal Google Cloud project sec-campus-maps; privacy.html is the only page without the sign-in.
- 2026-12-22: Oklahoma built by hand (McCasland Field House volleyball, Lloyd Noble Center basketball, L. Dale Mitchell Park baseball, Love's Field softball (2024, no photos yet), John Crain Field soccer; replay room + rack in Memorial Stadium, room 2030; stadium landmark). 40 photos, 9 by GPS (2023 survey); install photos have no GPS and are pinned at their venue. Left out: a replay screen showing an IP address, a TV showing public figures, an irrelevant lounge. Tips: Google Earth tiles measured 1.533 m/px in the pane today, so 1800d rows need ~0.0037 lat spacing (not 0.0075); close-ups at 500d were 0.165 m/px.
