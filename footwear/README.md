# Beyond 500 Miles

## Nine photographs in 25 minutes

- 5 min. Find indirect window light. Tape white paper to the floor. Put a ruler flat beside the soles. Keep dirt and damage intact. Turn off flash, filters and portrait mode.
- 3 min. Take one landscape photograph of all eight pairs together, outsoles up, with a little room around the edges.
- 15 min. Take one full-resolution overhead photograph per pair, both soles facing up, toes pointing up the frame. Keep left and right shoes on their respective sides, inner edges facing each other. Prop shoes with towels hidden underneath. Keep the lens parallel, same height, sharp heel to toe. Include a handwritten ID beside the ruler. Use N25-01 through N25-04 for Nimbus 25, N26-01 through N26-03 for Nimbus 26 and C26-01 for Cumulus 26. Number within models in any order.
- 2 min. Check for glare, blur and clipped heels. Upload originals as-is. No weighing, cleaning, editing or renaming.

## Reproduction

Work in a fresh private directory outside git. Use Python 3.12, fitdecode 0.11.0 and Pillow. Run read.py with the original export ZIP path as its argument, then analyze.py without arguments. Only use your own locally generated local.p. Check aggregate performance.json before copying into footwear. Never commit the cache, masks, raw files, coordinates or identifying metadata. The edition uses the Dec 12 2026 archive. Review narrative, sample sizes, date range and axes before regenerating with another archive. Missing quarters should remain gaps. Quarter rows contain UTC quarter, count and 25th, 50th and 75th percentiles in km/h. Mixed imported watch provenance is possible.

For the atlas copy manifest.csv to measurements.csv in private work. Match cards to inventory and verify anatomical sides. Supply manually traced full-frame masks per side, white foreground, black elsewhere, same oriented pixel dimensions as originals. photos.py reads originals/ and masks/ with rotation in degrees CCW and brightness factor. Inspect processed derivatives against originals before use. Grade visible zones against same-model design references, separately recording exposed foam and uncertainty in private notes. Never grade factory cutouts as damage. Leave ambiguous fields blank. No pressure inference. Only use reviewed processed images and a sanitized measurements.csv with original, mask and notes fields cleared for the build. Marker positions are schematic region keys. Confirm alignment before release. Replace the cover illustration with a metadata-free derivative of the group photo.

In footwear run python build.py to embed data and study.js into ../beyond-500.html. config.json selects demo or experimental atlas. No fallback. inventory.json contains expected pairs. literature.json gives comparison values only. The model computes results in memory. Verify 20 and 90 yield 16.36, and 20 and 180 yield 18. The template contains the derivation, references and limitations. The home page and its research/page.html source both include the series.
