---
name: cinematic-kikkoderiso-skills-blender
description: Build, light, bake, export and visually review editable cinematic stylized-realism 3D environments in Blender with Python, NumPy, Cycles and optional Blender MCP. Use for procedural architecture, streets, courtyards, gardens, props, vegetation, physically credible weathering, art direction, reference matching and Our Little World compatible static GLB assets.
---

# Cinematic Kikkoderiso

Create a new, editable environment at human scale. Start from the intended emotion, place, time and one recognizable action. Reuse the production method of Our Little World. Preserve its original piazza, Corralejo dunes and published assets. Work in a fresh output directory outside any source scene or game build.

## Locate the kit in any agent

Resolve this SKILL.md's directory as the kit root. Use absolute paths to its scripts and to the caller's own output folder. Do not assume the current directory is the skill directory. In Claude Code, Codex, Antigravity, OpenCode or any other client, use the available terminal to run Blender. Discover the executable with PATH or the user's BLENDER_BIN variable, then check its version. A working Blender installation is required. No proprietary agent API is required. If image inspection is unavailable, return the actual renders for review and identify the visual checks still pending. Follow the user's language.

For a non-urban starting point inspect [serra.py](references/serra.py). It builds a botanical gallery with a parametric glass vault, cast iron ribs, columns and planted borders. Adapt section profiles, lighting and composition to the requested subject. Do not default to a village when the user asks for an interior, landscape or industrial site.

## Plan the shot

1. Read [Metodo](references/metodo.md) for conventions and design decisions. Pick a reference frame and describe its dominant value masses, silhouette, material transitions and depth planes. Do not copy the arrangement of buildings.
2. Choose a hero, a quiet supporting plane and one foreground frame. Block at eye level in metres, Z up. Start at 30–45 mm on a 36 mm sensor. Check the image at thumbnail size before adding props. Use an intentional off-axis view and preserve believable verticals.
3. Derive a local material palette from climate, construction and age. Reserve saturated colour for a focal accent. Build real recesses, layered profiles, edge highlights, fasteners, thickness and drainage. Add weathering at plausible contact and runoff zones. Avoid flat cards, uniformly rounded plastic, repeated noise, arbitrary clutter and childlike proportions.
4. Compose a **new trusted Python recipe** outside the installed directory. Copy [portico.py](references/portico.py), then implement `compose(seed) -> (Stage, (preset, camera_xyz, target_xyz, lens_mm))`. Inspect [stage.py](scripts/stage.py) and [demos.py](scripts/demos.py) for real assembly examples. Use explicit seeds. For another architectural language, create new profiles with `olw.core.grid, extrude, lathe, sweep, tube` and add them with `Stage.add`. Use `olw.town` only when its construction idiom fits. Add local geometry to replace any placeholder visible in the shot.
5. Plant along light, water and support structures. Keep openings readable. Group furniture by use and leave walking space. Model the relationship between each prop and its support. Review ground contact, shadows and scale.

## Produce and inspect

Use Blender 5.3 with Cycles and bundled NumPy. Run from this skill directory. Substitute a real path for blender and a fresh destination for OUT. A recipe executes Python, so inspect it before running. Never reset a working interactive file. The scripts use an isolated background scene.

```text
blender -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- references/portico.py OUT draft 17
blender -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- forno OUT draft 17
blender -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- vigna OUT proof 17
blender -b --factory-startup --python-exit-code 1 -P scripts/produce.py -- fonte OUT final 17
blender -b --factory-startup --python-exit-code 1 -P scripts/verify.py -- OUT/fonte.blend
```

- When Blender MCP is requested, set `BLENDER_MCP_ADDON` to a trusted local single-file blender_mcp.py exposing BlenderMCPServer. Check the log for successful execute_code. This uses the add-on handler inside Blender without opening a network listener. Without the variable the Python entry point runs directly. Report which path ran.
- Pick honey for raking sunlight, sea for a leafy daytime canopy, blue for practical lights at dusk. Inspect [light.json](assets/light.json) and [materials.json](assets/materials.json). Change a working copy or recipe, keep the supplied defaults reproducible.
- Use distinct alphanumeric names for preview iterations. Any mode except final renders 864 × 486 at 10 samples. Final renders 1920 × 1080 at up to 80 samples, saves a packed blend and records metrics. A repeated name overwrites its output.
- Apply [QA](references/qa.md) after every pass. Open the images, record a concrete defect, revise the geometry or lighting and render again. Do not approve from a process exit code or polygon count. Preserve the initial and final frames and provide a comparison.
- For optional static game output follow [Web](references/web.md). Keep the editable Cycles master. Never substitute a custom GLB for the original world automatically.

Deliver the packed scene, renders, seed, recipe, comparison, observed shortcomings and verification results. Explicitly distinguish tested looks from untested genres, runtimes and performance budgets.
