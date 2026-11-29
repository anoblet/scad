# scad

Parametric OpenSCAD models for 3D printing.

This repo vendors BOSL2 under `lib/BOSL2/` and exports via the pinned OpenSCAD AppImage in `bin/` to keep CI/local outputs reproducible.

Run `python3 scripts/scad-export.py src/block.scad` to export a model beside its source file.

Install Node.js development dependencies with `pnpm install --frozen-lockfile` and run package scripts with `pnpm run <script>`.

## Docs

- Contract and conventions: `docs/scad-contract.md`
- Internal reusable modules: `docs/modules.md`
- Exporting models: `docs/exporting.md`
- Current repo inventory snapshot: `docs/package-inventory.md`
