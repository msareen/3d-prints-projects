# <project>: design specification

> Status: **draft**, revision 1. All dimensions in mm. Machine-readable twin:
> `spec.json` (same IDs). The model is built only from what is written here.

## 1. Purpose and context

What the part does, where it lives, what it touches, what loads it carries.

## 2. Inputs reviewed

| File | Kind | What it shows / says | Usable for |
|---|---|---|---|

## 3. Coordinate system and datum

- Origin:
- X:
- Y:
- Z: up, print direction; the part sits on Z = 0.
- Front of the part faces -Y (this is the front elevation).

## 4. Views and extracted dimensions

Extracted first, before the register: for each view, which inputs show it,
what its outline is, and every dimension read in it (verbatim callout, then
the D-ID it becomes). Front looks along +Y, side along -X, top and plan down
-Z; the plan is a horizontal section at the given Z. A feature must appear in
at least two views, or one of its three sizes is undefined.

### 4.1 Front elevation (looking along +Y; X right, Z up)

- Sources:
- Outline:

| ID | Dimension | Value | Read as (verbatim) | Source |
|---|---|---|---|---|

### 4.2 Side elevation (looking along -X; Y right, Z up)

- Sources:
- Outline:

| ID | Dimension | Value | Read as (verbatim) | Source |
|---|---|---|---|---|

### 4.3 Top elevation (looking down -Z; X right, Y up)

- Sources:
- Outline:

| ID | Dimension | Value | Read as (verbatim) | Source |
|---|---|---|---|---|

### 4.4 Plan section at Z = ? (looking down -Z; X right, Y up)

- Sources:
- Why this height:
- Outline (what the cut passes through: walls, holes, pockets):

| ID | Dimension | Value | Read as (verbatim) | Source |
|---|---|---|---|---|

## 5. Overall description

Plain-language description precise enough that someone could model the part
without seeing the inputs: main body, every feature, how they relate,
symmetry, edge treatment (fillets, chamfers).

## 6. Dimension register

| ID | Dimension | Value | Tol | Basis | Confidence | Critical | Source | Model param |
|---|---|---|---|---|---|---|---|---|

Basis: `given` (written in the text), `measured` (callout on a drawing/photo or
user's caliper value), `derived` (computed from other IDs, formula shown),
`estimated` (scaled from an image), `default` (design choice, no input).

## 7. Features

| ID | Feature | Count | Position (from datum) | Dimensions | Notes |
|---|---|---|---|---|---|

## 8. Consistency checks

Chains that must add up, symmetry, envelope; each with the arithmetic shown.

## 9. Print setup

Printer bed, nozzle, layer, material, supports, orientation (which face on the
bed and why), quantity, fits.

## 10. Assumptions

Numbered; each says what would change if it is wrong.

## 11. Open questions

| ID | Question | Blocking | Answer |
|---|---|---|---|
