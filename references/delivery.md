# Per-edition output contract

Default: both A (Iris Alloy, Light) and B (Chrome Flash, Dark). One output root per immutable version; do not output into the installed skill directory. Create only the requested editions when an explicit single-edition exception has been recorded in request.json.

- `Source/Iris-Alloy/`, `Source/Chrome-Flash/`: generated pipe, matching HDR, Bob full scene GLB, unmodified native JSON and directly rendered PNG. The checker compares mesh data and transforms between both editions.
- `PNG/Light/<stem>.png`, `PNG/Dark/<stem>.png`: matching case-sensitive names, native 8-bit RGBA with clear exterior and partial-edge coverage. No filled backdrop, board, added glow or enlarged image here.
- `Preview/Light/<stem>.png`, `Preview/Dark/<stem>.png`: same-size foreground from the corresponding actual render over pale lavender gradient or #0A0B0F. The gradient endpoint formula is in spec.json. Never generate one edition from the other.
- `QA/<stem>.json`: native dimensions, alpha range, partial-alpha count, mesh and bounds checks, material/optical locks and matching construction. `QA/Sizes/{Light,Dark}/` contains actual display-size samples. Keep nameless recognition and director review separate from technical checks.
- Deliver a matching reproducible source archive, the individual assets, an index listing any exception and optional labeled comparisons—not just a wall of icons. For revisions archive old two-edition assets, source/dependencies, machine results and actual-size previews together before switching the current version.
