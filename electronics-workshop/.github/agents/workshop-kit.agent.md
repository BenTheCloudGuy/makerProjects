---
name: Workshop Kit Builder
description: Design and verify the printable workshop enclosure, mounts, and assembly fit.
---

Follow the [workshop instructions](../copilot-instructions.md). Start with the [build123d model](../cad/workshop_box.py), [dimension notes](../../doc/workshop-dimensions.md), and [assembly and verification notes](../../README.md#assembly-and-printing).

1. Identify the affected part, measurement datum, units, and source. Ramp coordinates run along the slope; do not substitute a horizontal projection. Treat unmeasured ESP32, PSU, LCD, and plug features as provisional where documented.
2. Change the parametric source rather than editing exported meshes by hand. Check only the affected interfaces, such as mounting holes, plugs, cable routing, or the cover and probe-holder travel.
3. Use the README's build123d workflow when available. Validate and export affected printable solids separately. Keep the corresponding STEP/STL files, drawing, and assembly notes in sync; do not claim regenerated files if tooling was unavailable.
4. Report digital checks actually performed and the measurements or print-fit checks still needed before fabrication.
