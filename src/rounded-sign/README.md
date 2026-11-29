# Rounded rectangular sign

Open `rounded-sign.scad` and change `label`, `fontSize`, or `font`. The plate
automatically follows the rendered text's bounding box, with exactly **10 mm
(1 cm) on each of the four sides**. Font bearings and descenders are accounted
for; sizing does not use character counts or the font's line height.

The sign is centered in XY, rests at Z = 0, and has flush white lettering in a black plate.
Preview and exports place the text face down on the build plate, with both
material parts kept in the same orientation and aligned coordinates.
Defaults are a 2 mm total plate thickness, 1 mm text inlay depth (`textHeight`),
and 4 mm corner radii. The text inlay depth must be less than the plate
thickness, leaving a solid backing. `cornerRadius` can range
from greater than zero to 10 mm, keeping the text bounding box within the
straight portions of the plate. Padding is fixed; changing font size does not
scale it. The 10 mm measurement is to the four outer bounding edges, rather
than a constant distance to every point on the rounded perimeter.

Use a recent OpenSCAD build with `textmetrics()` support. If experimental,
enable **textmetrics** in Preferences > Features or pass `--enable=textmetrics`
on the command line. See the [OpenSCAD feature documentation](https://github.com/openscad/openscad/wiki/Experimental-Features).
The model registers the bundled [Google Sans](https://fonts.google.com/specimen/Google+Sans)
font in `fonts/GoogleSans.ttf` and uses its Bold style by default. No system font
installation is required when opening this model. The font comes from the
[Google Fonts repository](https://github.com/google/fonts/tree/main/ofl/googlesans);
its license and trademark notice are included in `fonts/`.
Labels must be a single line containing visible text; empty and whitespace-only
labels are rejected.

Export from the repository root with Python 3 and a compatible OpenSCAD:

```sh
python3 src/rounded-sign/export.py
# Optional overrides:
python3 src/rounded-sign/export.py --openscad ./OpenSCAD-2026.11.18-x86_64.AppImage -D 'label="Please close the door"' -D 'fontSize=16'
```

The script uses OpenSCAD on PATH or the single root `OpenSCAD*.AppImage`.
All generated files are written beside `rounded-sign.scad` in `src/rounded-sign/`,
regardless of the directory from which the script is run.
It renders each material separately and packages `src/rounded-sign/sign.3mf`
as one assembly containing two named mesh objects: **Black base** and
**White lettering**, with distinct base material colors. Both retain their
original coordinates, so the lettering stays flush inside the plate. Direct
OpenSCAD export of the combined model merges the geometry; use this script
for the multipart 3MF.

Slicers may require assigning the two parts to black and white filament slots;
3MF material colors do not configure a printer's filament slots. Expand the
sign's parts in the slicer's object list to select each material volume.
The script also exports `base.stl` and `text.stl` as a fallback. Import both
as parts of one object and preserve their original positions. Do not drop the
text part onto the build plate independently. STL does not store colors.
`part="all"` is the model default for preview and combined exports.

The root `OpenSCAD-2026.11.18-x86_64.AppImage` was verified with this model.
The script sets `QT_QPA_PLATFORM=offscreen` and `APPIMAGE_EXTRACT_AND_RUN=1`
unless already set. This build supports `textmetrics()` without an
experimental feature flag.

For reuse, `use <rounded-sign.scad>` imports `rounded_sign(...)` without emitting
the default sign. Include the repository's `common.scad` in the calling model
to set tessellation defaults, and register the font with
`use <path/to/rounded-sign/fonts/GoogleSans.ttf>` (relative to the calling file).

This checkout does not contain the documented `scad:validate` / `scad:release`
scripts, export manifest, or pinned `bin/` AppImage. Use the model export script
above until that export tooling is available.
