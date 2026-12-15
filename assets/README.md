# Map boundary asset

`us-state-boundaries.svg` is a static SVG rendered from `us-atlas-states-10m.json` (us-atlas v3). It contains U.S. state outlines, including Alaska and Hawaii insets, so the report can display map boundaries without relying on a mapping service at page load.

The source topology is distributed by the [us-atlas project](https://github.com/topojson/us-atlas) and is derived from U.S. Census Bureau cartographic boundary data. The included topology/SVG follow the project license in `US-ATLAS-LICENSE.txt`. Rebuild the SVG with `python scripts/build_us_state_map.py`.
