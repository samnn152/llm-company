# Design Brief Rule

- Boss owns design interpretation.
- Boss reads Figma/design context and converts it into a scoped UI brief before delegation.
- Employee receives the UI brief by default, not the full design context.
- Employee may inspect only the exact Figma frames, components, assets, or states listed in `allowed_design_refs`.
- Employee develops UI from `ui_brief`, `allowed_design_refs`, failing tests, existing code style, and TODO markers.
- Intern should not inspect Figma unless the task is a tiny exact asset or text lookup approved by Boss.
- If Employee finds ambiguity or mismatch between UI brief, BA docs, and design, Employee must report back instead of reinterpreting the feature.
- This rule prevents double reading, token waste, and divergent design interpretation.
