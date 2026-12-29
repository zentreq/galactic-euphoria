# EBB 921 gesture plates

Four original flat transparent SVG master diagrams and their PNG previews. The latter are rendered at 1.5× for mobile display and are used in the manual. The chassis here is a control schematic, not an engineering drawing; see the v3 hardware plates for the manufacturer's panel and connector locations.

Recreate SVGs: `python3 draw-ebb-921.py`. Render previews: `for f in ebb-921-*.svg; do inkscape "$f" --export-width=1140 --export-filename="${f%.svg}.png"; done`.
