# Iris Alloy & Chrome Flash 3D Icons

Product v1.0.0 · 20 designs · [Preview the collection](https://intobrand.design/3d/iris-alloy-chrome-flash) · [Download all 20 designs](https://intobrand.design/iris-alloy-chrome-flash-assets.zip)

Create two metal finishes from one geometry and camera. The website collection contains 20 paired designs (40 PNGs).

## Install the design skill

```sh
npx skills add intobrand/iris-alloy-chrome-flash-3d-icons
```

Open [SKILL.md](SKILL.md) with your concept, target size and output folder. The installation includes the [style specification](spec.json) and [indexed resources](skill-resources.json). Download the finished collection separately from intobrand.design.

## Renderer and delivery
This is a renderer-agnostic PBR construction guide. Designers can use any PBR + HDRI tool, including Blender, Cinema 4D, Houdini or Maya.
1. Agents first check `blender --version`, then `/Applications/Blender.app/Contents/MacOS/Blender` on macOS. Prefer Blender's headless CLI, Cycles and native glTF 2.0 export.
2. Otherwise check installed scriptable engines such as Bob (`bob version`, `bob spec`, then `bob eval --scene` for the complete scene) or a user-specified renderer.
3. If none works, offer [Blender](https://www.blender.org/download/) (macOS: `brew install --cask blender`) or [Bob v1.0.3](https://github.com/bndrwe/bob/releases/tag/v1.0.3). Wait for approval. Never simulate a 3D result with flat artwork.
Bob is [MIT licensed](https://github.com/bndrwe/bob/blob/v1.0.3/LICENSE). The release has one executable, `bob-linux-x86_64`. On Linux x86-64 download it with SHA256SUMS, run `sha256sum -c SHA256SUMS` before `chmod +x bob-linux-x86_64`, then place it on PATH as `bob`. See [platform instructions](https://github.com/bndrwe/bob/blob/v1.0.3/README.md) for Docker on macOS or WSL on Windows. No renderer is bundled.

For project work, deliver PNG or PNG + GLB as requested in the project directory. Keep the installed Skill unchanged. For a collection release update the separate asset manifest, version, README and license.

In Blender use Cycles with Film Transparent and RGBA output. Set Z-up, front -Y and the camera and main light on the -Y side looking toward the origin. Keep geometry and camera fixed. Use the HDR environments under runtime/rigs/ with the strengths in spec.json. These are reflection environments, not dye ramps.

At roughly 2 m subject width start with normalized rectangular area lights in spec order. For Iris use 36:32:20 (try 360, 320, 200 W). For Chrome use 5:4 (try 50, 40 W). These trial powers are not measured conversions. Prefer ACES, use Filmic if unavailable. Adjust overall intensity against examples/anchor-pair.jpg without clipping the chrome highlights. Inspect both finishes before exporting binary glTF with embedded resources if requested.

The included Python tools implement the optional Bob workflow only.

## Optional Bob workflow

**Tested runtime:** Linux x86_64; Bob 1.0.3 (run `bob version`), Python 3.10+ and Pillow. Bob's tested Linux executable SHA-256 is `ebcb7e79f46af209b80297e2a1a88e5ee8f0501f206c194c0f1b3a894f70bc2a`; obtain the correct build from the [Bob release](https://github.com/bndrwe/bob/releases/tag/v1.0.3). No runtime program is bundled. Install Pillow if the Python environment does not already have it. No other Python package is needed.

## Try the complete loop
From the extracted skill directory, run:

```sh
python3 runtime/build.py examples/06-to-do-list.bobpart examples/06-to-do-list.camera.json ../first-look --quality proof --execute
python3 runtime/check.py ../first-look
```

The file to compare in both editions is `06-to-do-list.png`. Open `../first-look/Preview/Light/06-to-do-list.png` and its Dark counterpart, plus the native 128 and 64 px reductions in `QA/Sizes/`. Compare the check marks, the separation between rows and the exposed return edge. The bundled anchors are full intermediate geometry examples from the existing collection; the package does not ship all production models.

## Make something new
1. Author your own plain-text Bob fragment, e.g. `your-symbol.bobpart`. Start with a load-bearing silhouette and one diagnostic relationship, not a renamed copy of an anchor. Use one named solid or helper per line, add actual depth, chamfers, support and negative space. For each rendered solid, append a locked per-preset material pair, for example the following **syntax illustration**, not a finished icon:
   ```text
   main_body = box(1.20,.38,.72) | fillet(all,.1,segs=6) | {{iris/smoke}} | smooth(45)
   ```
   The left name selects an A role, the right a B role. See [preset keys](references/presets.md). Geometry is identical on both sides. Put no lighting, camera, texture files or render instructions in the fragment. Lowercase ASCII hyphenated file stems are portable.
2. Make a matching camera JSON with exactly `eye`, `target`, `fov` (degrees): `{"eye":[2.55,-4.4,1.52],"target":[0,-0.015,0.003],"fov":24.7}`. This is a starting pose, not a universal setting. Render a proof; use a separate output directory to try a second angle. Inspect the actual images before selecting the final shared camera.
3. Run the same command as above with your source + camera, an unused output directory, and `--quality final --execute`. This is a native 768-square A 80-spp / B 128-spp pair. No baked backgrounds, compositing, optical recolors or upscaling in the deliverable PNGs. Review any other required square size first; do not mislabel a proof as full resolution. A single-edition request can use `--single B --reason "Requester explicitly requested Chrome Flash only"`. An existing nonempty directory is refused.
4. Run `runtime/check.py OUTPUT` for a fresh engineering report, then perform independent visual and semantic review. Add a named reference and version with each delivery. Save changed outputs as a new immutable version; retain prior native PNGs, matching previews and reproducible sources.

## What is rendered
Omit `--execute` to write the full scenes only. The actual Bob invocation inside a scene directory is:
```sh
bob eval --scene --json --out MODEL.glb --render MODEL.png MODEL.pipe > MODEL.json
```
Replace MODEL with the exact filename stem. Do not omit `--scene`: an apparently complete PNG can accompany a GLB containing only the last part. Keep the HDR beside its pipe. For manually run scenes, copy the resulting PNG to the matching `PNG/Light` or `PNG/Dark` and run the checker. Scene and delivery trees are described in [the output contract](references/delivery.md).

The original GLB preserves real geometry and base PBR. Some viewers omit Bob procedural anisotropy, gradients or the studio; their preview will not necessarily match the original PNG. HDR and exposure affect reflections during rendering. RGBA alpha is coverage, not an instruction for recomputing refraction on arbitrary backgrounds. See [RIGHTS.md](RIGHTS.md).

## License

See [LICENSE.txt](LICENSE.txt) for commercial use and redistribution terms. Showcase banners and editable layouts are excluded.
