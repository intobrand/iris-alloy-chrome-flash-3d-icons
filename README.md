# Iris Alloy / Chrome Flash · 3D Icons

[Preview Iris Alloy & Chrome Flash 3D Icons](https://intobrand.design/3d/iris-alloy-chrome-flash) · 20 designs · v1.0.0

Install this skill:

```sh
npx skills add intobrand/iris-alloy-chrome-flash-3d-icons
```

Commercial end use is allowed under the [intobrand Free Commercial License](LICENSE.txt). Do not resell or redistribute the files as a standalone asset pack.

A portable design skill for static business symbols: two real metal/lighting systems, one editable geometry and camera per subject. The skill directory is self-contained; Bob itself is a separate runtime. Place the extracted `iris-alloy-chrome-flash-3d-icons/` directory in the skill directory of your chosen agent, or open its [SKILL.md](SKILL.md) directly. No sign-in, cloud provider, network service, or parent package is required by the renderer once dependencies are installed.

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
