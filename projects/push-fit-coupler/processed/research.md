# Adapter research — 2026-11-27

## Primary sources

- [BIQU PC4-M6 fitting](https://biqu.equipment/products/pc4-m6-bowden-fitting): manufacturer product description specifies M6 connection, 4 mm OD PTFE tube, 1.75 mm filament, brass body and push-fit tube locking. This supports the functional arrangement, not dimensions of the user's 3DINNOVATIONS fitting. Product image retrieval failed; no dimensions were inferred from unavailable images.
- [PISCO part-number table](https://www.pisco.co.jp/media/pdf_en/usa/standard_Find_Part_Number.pdf): search-indexed manufacturer table distinguishes PC4-M6 (4 mm tube, M6×1.0) from PC4-01 (4 mm tube, R1/8). Direct retrieval encountered a JavaScript challenge. Use only the indexed designation information; it does not identify the user's mixed-label listing.
- [Bambu Lab PTFE coupler](https://bambulab-eu.myshopify.com/en-it/products/ptfe-tube-coupler): official store describes a directional tube-to-tube connector with IN and OUT ends. This explains the original component's role, but does not dimension the custom Anti-Gravity Handle mount or prove the exact lock geometry.

## Original mount evidence and limits

Exact-title searches found indexed aggregator entries for the user's model and designer, but did not yield an accessible original MakerWorld design page or dimensioned mating drawing. Consequently, the supplied 3MF and its embedded designer description remain the primary source for the actual mount. The embedded description says the mount attaches the original Bambu push-fit connector to the Anti-Gravity Handle. Source photos show the connector on the green bracket. Do not describe internet research as verification of the original locking interface.

## Design implications (proposals, not verified geometry)

1. Preserve the supplied handle attachment geometry and derive the adapter's mounting interface from that mesh.
2. Use the user's confirmed M6×1, 5 mm exposed thread. PC4-01 in the listing's style field does not override this confirmation.
3. Place the fitting on an exposed threaded face, keeping its hex available for installation and its collar accessible for tube release. Avoid a hex-shaped pocket unless the actual hex size is known. This can remove the need for a precise hex-pocket fit, but nearby bracket clearance still needs geometric verification.
4. Intended path: bare filament → printed lead-in/passage → metal fitting bore → PTFE tube. The tube's grip is supplied by the fitting; the printed lock retains the adapter in the original bracket. These are separate functions.
5. The printed mounting lock needs an axial stop and anti-rotation feature. Exact dimensions, assembly motion and overlaps remain to be established from mesh analysis before approving a complete specification.

Research clarifies operation and the thread designation. It does not establish full dimensions for the user's exact fitting or complete the adapter design.
