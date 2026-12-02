# Exporting

Use Python 3 to export one or more OpenSCAD models. Each output is written beside
its source `.scad` file.

```sh
python3 scripts/export.py src/block.scad
python3 scripts/export.py -f stl -f png src/block.scad src/bowl/bowl.scad
```

The default format is 3MF.
Use `-f` to select native OpenSCAD formats for the supplied models. Use `-D`
for parameter overrides. Both options can be repeated.

The exporter uses the OpenSCAD AppImage when `bin/` contains exactly one, or
OpenSCAD on PATH otherwise. Use `--openscad` to select a specific executable.
Existing files with the same output names are overwritten.
