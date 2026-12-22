# Two finishes; six decisions

Do not treat Light and Dark as a theme switch. They are delivery-folder names for two independent Bob scenes. The exact material calls, area sources, environment strength, render settings and HDR digests are in [spec.json](../spec.json). The authored HDRs are bundled under runtime/rigs/. Do not substitute a generic studio, raise all lights, add bloom, or tint an existing render.

| Role in a surface | Iris Alloy / A key | Chrome Flash / B key |
|---|---|---|
| Large defining body | `iris` for anodised blue-violet to silver-violet; `satin` for a quieter lavender body | `platinum` or `nickel`; use `smoke` on a bright face behind a fine mark |
| Structural return or groove | `titanium` | `smoke` or `ruthenium` |
| A short polished edge or connection | `polished` | `rhodium`; not every edge needs mirror chrome |
| Secondary satin accent | `pearl` | `nickel` |
| A positive mark, status inset, small functional cap | `inlay` | `bright` with sufficient background contrast |
| Optically clear span when construction demands it | `optical` for selective inset coverage only | No glass preset. Leave the geometry open or choose a metal role that preserves the same meaning. Do not rely on seeing through an opaque B span. |

Roles are chosen independently from these *locked* sets; the table shows plausible pairings, not a required one-to-one map. The Iris interior is restrained and generally cooler/more chromatic than its trim. The B studio introduces a few cyan/violet ribbons into true full metallic surfaces. Bright bands should reveal normals, not run around the whole form as a glow. Keep fixing assignments or geometry rather than compensating by changing the approved rigs.

**Lighting:** A supplies broad cool key plus warm and cool narrower returns, a lavender environment with negative fill, and −0.20 exposure. B uses near-black studio gaps with two low-power broad/narrow sources, a separate ribbon HDR at 1.05 strength and neutral exposure. The two HDR files are not interchangeable. Keep geometric orientation and framing identical for an A/B pair.
