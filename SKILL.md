---
name: iris-alloy-chrome-flash-3d-icons
description: Create editable, compact 3D icons for symbolic SaaS, Web3 and AI product functions in two matched metal editions, Iris Alloy and Chrome Flash. Use to design a new symbol, extend a set or audit a member of this specific icon family.
metadata:
  version: "1.0.0"
  medium: "static-3d"
---
# Iris Alloy / Chrome Flash

Build one spatial idea that reads without a caption. Give it two independent optical treatments: cool lavender anodised alloy against light lavender, and smoked/polished chrome against near black. The editions must show **the same construction, through the same lens**. They are not a daylight render with its background replaced.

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

## Decide what to build

Identify the service action or state, its use in the interface, target size and the closest concept it must not be mistaken for. A dimensional object is welcome when it symbolizes a business function: a wallet stores value; a transaction moves it. A lock guards something; access establishes who may enter. In Web3, distinguish an asset, an agreement and a network by the relation between their parts. In AI, show what is received, organized or produced instead of attaching sparkles to an unspecified box.

This is not product visualization, an animal/plant set, a scene diorama, or a catalogue of literal devices. Ask before crossing scope. Use both finishes by default. Omit one **only** when the requester explicitly specifies a single finish; record the requested finish and exception.

## Construct the next icon

1. Describe its meaning as a verb and an object. Draw two genuinely different silhouette ideas. Pick the one with the clearest functional relationship at 64 px: a member enters a slot, a core is held, a connector reaches its destination, a state changes. A second gesture should disambiguate the primary one, not compete with it.
2. Give the useful element physical thickness. Work around the origin with one compact mass, a functional insert or secondary mass, and one legible reveal, return, notch or opening. Use restrained rounding; preserve the flat planes that reflect light and the dark grooves that distinguish structure. Every pin, inlay or loop must connect, frame, support or communicate something. Do not turn every subject into a plaque, a sphere with a badge, or a field of thin rods.
3. Choose the view to expose the mechanism. Face −Y in a Z-up scene; start near a shallow three-quarter view, then move the camera if it hides a key gap or confuses direction. Check a second angle for unsupported or paper-thin parts. Keep meaningful edges inside the frame. A projected long dimension near three quarters of the square is a useful starting point, not an identical scale or pose for every subject. Save **one** named-part geometry fragment and one camera file. No camera or mesh edits between A and B.
4. Assign a role to each surface using [the preset guide](references/presets.md) and [spec.json](spec.json). Iris Alloy: use iris for the core, satin lavender on bodies, polished lilac for a short line of return, titanium in a deep recess. Chrome Flash: use platinum or satin nickel for broad bright forms, smoke chrome or ruthenium behind a bright semantic mark, and polished rhodium on selected edges. Preserve useful changes in roughness. The dark variant's color flashes belong to studio reflections, not colored paint or emission. A broad panel need not use the brightest metal.
5. Compose and **render both studios**, then directly look at the low-sample PNGs on their specified backgrounds, both at native size and at real 128/64 px. Fix the cause in geometry, framing or a material role. View the corrected pair before committing the final render. For Bob, use [the optional workflow](README.md) for exact scripts and output paths. Do not submit a proof or an upscale as a final.
6. Deliver the requested formats per edition. Keep editable scenes, render settings, previews and QA with the working files. Look at edges, function, thickness and reflection comfort separately; machine checks alone cannot determine whether viewers recognize it. Judges should first name it without a caption, then judge series fit. Publish only on separate authorization.

## Recognizable details, not generic hardware

| Diagnostic | Remedy |
|---|---|
| A to-do symbol reads as a screen or server stack | Separate thick task rows and show the open versus checked states. Try two real raised ticks and a genuinely hollow control; inspect whether these marks still read in chrome. Do **not** repeat the three-row recipe for unrelated concepts. |
| Everything shines equally and marks vanish | Keep the studio. Put the functional mark against a quieter role (bright silver on smoke, for example); reserve the tightest specular stripe for a small return. Inspect the dark edition first. |
| A cloud, brain or network looks like a loose bag of spheres | Establish the hosting mass or join and a small number of intelligible routes. Reduce redundant links instead of making all struts glow. |
| A metal finish looks like flat purple plastic or a blown white slab | Reveal an actual sidewall or recessed core; compare the outline without the strongest reflection. Split broad and trim roles, verify the correct HDR, then rerender. Do not repair painted highlights in the PNG. |
| Geometry is visible only in one edition | Verify a true opening, move an obscuring piece, or select a better shared camera. Recheck both; do not rescue just one edition by moving parts. |

[Anchors](examples/README.md) show the same construction under both optical systems. They are calibration examples, not substitute geometry for a new concept. For a clean test on a genuinely new subject, use the package alone and report engineering validity, nameless recognition and aesthetic judgment separately.
