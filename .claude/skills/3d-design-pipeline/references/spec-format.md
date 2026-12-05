# spec.json format (`design-pipeline/spec@1`)

`pipeline.py check` validates it, and `build` / `finalize` run the same check.
All lengths are in mm, and all positions are model coordinates from the datum
(Z up, print orientation, front faces -Y).

```jsonc
{
  "schema": "design-pipeline/spec@1",
  "project": "wall-hook",               // = folder name under projects/
  "status": "draft",                    // draft | confirmed (only the user confirms)
  "revision": 1,                        // bump on every change after confirmation
  "units": "mm",                        // always mm
  "summary": "Single hook for a 30 mm towel ring, screwed to a wall ...",
  "inputs": [
    {"file": "input/sketch.jpg", "kind": "sketch", "notes": "side view with 5 callouts"}
  ],
  "datum": {
    "origin": "centre of the back plate, on its bed face",
    "x": "along the plate width, left to right seen from the front",
    "y": "towards the back (front faces -Y)",
    "z": "up = print direction; the part sits on Z = 0"
  },
  "envelope": {"x": 40, "y": 35, "z": 60, "tolerance": 0.5},   // overall model size, checked by `draw`
  "print": {                            // the same values as in build.py: `check` compares them
    "printer_bed": [220, 220, 250],     // -> PRINTER_BED
    "nozzle": 0.4,                      // -> NOZZLE
    "layer": 0.2,                       // -> LAYER
    "material": "PETG",                 // -> MATERIAL (the primary material)
    "materials": ["PETG", "PLA"],       // optional: one output/<MAT>/ release each; [0] == material
    "supports": false,                  // -> SUPPORTS_ALLOWED
    "orientation": "back plate flat on the bed, hook pointing up",
    "quantity": 2
  },
  "parts": [{"name": "wall-hook", "description": "one piece"}],
  "views": {                            // stage 1, extracted first: see spec-extraction.md §3
    "front": {
      "looking": "along +Y (viewer at the -Y side); X right, Z up",
      "sources": ["input/sketch.jpg"],  // inputs that show this view
      "outline": "rectangular back plate 40 x 60, hook arm hidden behind it, two screw holes on the centre line",
      "dims": ["D1", "D2", "D5"],       // every dimension read (or checked) in this view
      "features": ["F1"],
      "notes": "sketch is drawn standing; its height is model Z"
    },
    "side":  {"looking": "along -X; Y right, Z up", "sources": [], "outline": "...", "dims": ["D2", "D3"], "features": ["F1"]},
    "top":   {"looking": "down -Z; X right, Y up",  "sources": [], "outline": "...", "dims": ["D1", "D3"], "features": []},
    "plan":  {"looking": "section at cut_z, down -Z", "cut_z": 2.0,   // = drawing.plan_cut_z
              "sources": [], "outline": "cut through the plate and both screw holes", "dims": ["D4"], "features": ["F1"]}
  },
  "dimensions": [
    {
      "id": "D1",                       // D + number, unique, never reused
      "name": "plate width",
      "value": 40.0,                    // mm, number
      "tol": "±0.3",                    // optional: number or text; the largest number is used
      "material_values": {"PLA": 0.4},  // optional: this size for a secondary material (needs param)
      "basis": "measured",              // given | measured | derived | estimated | default
      "confidence": "high",             // high | medium | low
      "critical": false,
      "source": "input/sketch.jpg: callout '40' across the plate, top edge",
      "fit": null,                      // press | snug | sliding | free for mating sizes
      "param": "PLATE_W"                // optional: the build.py name that must equal `value`
    }
  ],
  "features": [
    {"id": "F1", "name": "countersunk screw hole", "count": 2,
     "position": "x = 0, z = 12 and z = 48 (on the centre line)",
     "dims": ["D4", "D5"], "notes": "through the plate, countersink on the front face"}
  ],
  "assumptions": ["A1: plate corners R3 (not shown in the sketch) ..."],
  "open_questions": [
    {"id": "Q1", "question": "Is the 30 mm the ring's outer or wire diameter?", "blocking": true, "answer": null}
  ],
  "drawing": {
    "plan_cut_z": 2.0,                  // plan-view section height; null = views.plan.cut_z, else mid height
    "dimensions": [ /* annotations: see drawings.md */ ]
  }
}
```

## What `check` enforces

Always:
- unique `D<n>` ids; a numeric `value`; `basis`, `confidence` and `source`
  present and valid;
- `features[].dims` refer to existing ids;
- every `param` exists in build.py and has a **literal value equal to the
  spec value** (build.py is parsed, never executed for this check);
- `print.*` equals PRINTER_BED, NOZZLE, LAYER, MATERIAL and SUPPORTS_ALLOWED in build.py;
- every entry of `print.materials` has a profile in `materials/<MAT>.json`, and
  `print.materials[0]` equals `print.material`;
- build.py `NAME` is a valid part name.

Views (`check_views`):
- unknown dimension or feature IDs in `views.*.dims` / `features` are errors;
- `views.plan.cut_z` must be a number or null; a different `drawing.plan_cut_z` warns;
- a dimension in no view, a feature in fewer than two views, and an annotation in
  `drawing.dimensions` whose view does not list that dimension all warn;
- a spec without `views` (written before this step existed) only warns.

Warnings in `draft`, which become errors once `confirmed`:
- empty summary, datum, print or parts;
- a critical dimension that is `estimated`, `default` or `confidence: low`;
- a blocking open question without an `answer`;
- a missing view (front, side, top, plan) or an empty `outline`;
- a critical dimension listed in no view.

## Linking to build.py

Link a dimension to a parameter only when the parameter **is** that number
(`PLATE_W = 40.0  # D1 plate width (measured, sketch.jpg)`). Values that the
build derives, such as a hole diameter of `SCREW_D + 2 * CLEAR`, link the
input (`SCREW_D` to the screw-shank dimension), not the result. Put the
dimension ID first in every parameter comment, so a reader can trace each
number back to its source.
