# Gym design pack · two colours

## Colours

| Role | Colour |
|---|---|
| Floor, page background, icon glyphs | White `#ffffff` |
| Device areas, icon tiles, pillar, door, compass | Sage `#6b7f7a` |

## What's inside

- `floor-plan/`
  - `gym-floor-plan` — plan only (SVG, PNG at 2×, PDF)
  - `gym-floor-plan-with-legend` — plan with legend and sketch labels (SVG, PNG, PDF)
- `icons/`
  - `icon-sheet` — all 23 icons on one page (SVG, PNG, PDF)
  - `svg/tile/` — white glyph on a sage rounded square (128 × 128, 24 px corner radius)
  - `svg/white/` — white glyph only, for use on sage or dark backgrounds (120 × 132)
  - `svg/sage/` — sage glyph only, for use on white (120 × 132)
  - `png/tile-512/` and `png/sage-512/` — the same at 512 px
- `layout/`
  - `layout.json` and `layout.csv` — position and size of every device in metres

## Layout

The room is 16 × 10.5 m, with north to the right of the page. Coordinates start at the room's top-left corner, with x running right and y running down. `width_m` and `depth_m` are the device's footprint. On the plan, 1 m is 60 px.

## Icon rules

- Drawn front-on on a 120 × 132 grid, as flat rounded shapes with gaps between parts and no outlines.
- Metal parts are 9.5 wide.
- Handles are 14 × 28.
- Seats are 56 × 12.7 and backrests are 32 × 46.
