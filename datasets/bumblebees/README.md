# US bumblebees, four species (128 x 128 photos)

- **Name in loaders:** `bumblebees`
- **Source:** iNaturalist research-grade observations of Bombus in the US, harvested 2026-12-01 (Soundbendor lab copy)
- **License:** Per photo, as listed in photos.csv: CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA (no ND photos). Credit each photographer as in photos.csv
- **Cite:** iNaturalist contributors (2026). iNaturalist research-grade observations, https://www.inaturalist.org. Photographers credited per photo in photos.csv
- **Used by:** Activity 15 (cs434.load_bees())
- **Built:** 2026-12-03 by `tools/make_bees.py` (a derived subset; see below)

4,000 photos, 1,000 for each of four US species with different color patterns: *Bombus fervidus* (golden northern), *impatiens* (common eastern), *melanopygus* (black-tailed) and *ternarius* (tricolored). One photo per observation (its first), center-cropped to a square, resized to 128 x 128 and stored as JPEG (quality 90). `bumblebees-128.npz` holds `jpeg` (all photos' bytes, concatenated), `offsets` (where each photo starts and ends), `y` (species index) and `species` (names, alphabetical). Load it with `cs434.load_bees()`, which decodes the photos into a (4000, 128, 128, 3) uint8 array. `photos.csv` lists each photo's observation, license and attribution, in the same order.

| File | Bytes | SHA-256 |
|---|---|---|
| `bumblebees-128.npz` | 32124907 | `cc26e75ee69ca4b9b9f1c5b149490511e0a1d5e5a43c11ea06ace915b46c14f2` |
| `photos.csv` | 708521 | `edeca0dc6c4785bda7fd51cd5c8e3d09fc8657c81d28d7324facc1e2fff6d079` |
