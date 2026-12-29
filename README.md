# College campus maps

Hawk-Eye 3D campus maps of the SEC venues where we run replay (baseball, basketball, softball, soccer, volleyball).

**Live site:** https://bosticdon.github.io/college_campus_maps/ (after GitHub Pages is turned on)

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | Landing page: all 16 SEC schools, browse by school, sport or photo location |
| `schools/alabama/` | University of Alabama 3D map (same layout as UGA)
| `schools/arkansas/` | University of Arkansas 3D map (same layout as UGA) |
| `schools/auburn/` | Auburn University 3D map (same layout as UGA) |
| `schools/florida/` | University of Florida 3D map (same layout as UGA; built from OpenStreetMap, no hardware photos yet) |
| `schools/kentucky/` | University of Kentucky 3D map (same layout as UGA) |
| `schools/lsu/` | LSU 3D map (same layout as UGA) |
| `schools/olemiss/` | Ole Miss 3D map (same layout as UGA) |
| `schools/msstate/` | Mississippi State 3D map (same layout as UGA) |
| `schools/oklahoma/` | Oklahoma 3D map (same layout as UGA) |
| `schools/southcarolina/` | South Carolina 3D map (same layout as UGA) |
| `schools/missouri/` | Missouri 3D map (same layout as UGA) |
| `schools/tennessee/` | Tennessee 3D map (same layout as UGA) |
| `schools/texas/` | Texas 3D map (same layout as UGA) |
| `schools/texasam/` | Texas A&M 3D map (same layout as UGA) |
| `schools/vanderbilt/` | Vanderbilt 3D map (same layout as UGA) |
| `tools/` | Build scripts and RUNBOOK.md for adding a school |
| `schools/uga/` | University of Georgia 3D map (`index.html`), ground maps (`g/`), hardware photos (`p/`) and the card preview image |
| `assets/logo.svg` | Hawk-Eye logo |
| `data/` | Source map data: county and OpenStreetMap outlines used to build each campus |

## Links into a map

Each school's map accepts these options in its address:

- `schools/uga/?tour=1` starts the guided tour
- `schools/uga/?sport=basketball` flies to the venue for that sport
- `schools/uga/?venue=foley` flies to a venue by id
- `schools/uga/?photo=IMG_0714` opens a hardware photo where it was taken

## Adding a school

1. Put its map in `schools/<id>/` (same layout as `schools/uga/`).
2. In `index.html`, find the school in `SCHOOLS`, add `live:true`, `img`, and its `venues`, then add its photos to `PHOTOS`.

Schools without a map show "Waiting on 3D render".

## Note

GitHub Pages sites are public, so anyone with the link can see the hardware photos.
