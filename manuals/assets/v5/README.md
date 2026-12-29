# EBB 922 illustrated control and gesture plates

Original transparent SVG master drawings with PNG previews used for dependable mobile display. Schematic control maps are not measured chassis drawings. Pattern mask cells are derived from the exact 922 source: Grid 0xffff, Sync 0xb6d5, Stutter 0x7777, Scatter 0xeded; React can override a rest. Generate SVG: `python3 draw-ebb-922.py`. Render: `for f in ebb-922-*.svg; do inkscape "$f" --export-width=1140 --export-filename="${f%.svg}.png"; done`.
