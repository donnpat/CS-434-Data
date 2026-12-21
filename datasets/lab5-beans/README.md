# Bean leaf diseases (Lab 5)

- **Name in loaders:** `lab5-beans`
- **Source:** Makerere AI Lab, https://huggingface.co/datasets/AI-Lab-Makerere/beans (https://github.com/AI-Lab-Makerere/ibean/)
- **License:** MIT (dataset card tag `license:mit`)
- **Cite:** Makerere AI Lab (2020). Bean disease dataset. https://github.com/AI-Lab-Makerere/ibean/
- **Used by:** Lab 5 (`lab5_tests.download("beans")`)
- **Built:** 2026-12-20 by `lab/lab5/make_data.py` in the course repo (a derived subset; see below)

`beans.csv` (columns `id`, `file`, `label`, `split`) and `beans-images.zip` (`images/<id>.jpg`): 1,295 photos of bean leaves taken in Uganda, labeled `angular_leaf_spot`, `bean_rust` or `healthy`. Changes: images resized to 224 x 224 and saved as JPEG (quality 90); the official train (1,034), validation (133) and test (128) splits are kept; ids are new. **Test labels are left empty**: Lab 5 scores test predictions on Gradescope.

| File | Bytes | SHA-256 |
|---|---|---|
| `beans-images.zip` | 26854563 | `e228daef4eb81670048e70c3784e79207b6b674be9a0e56bc487b8a0c8779d48` |
| `beans.csv` | 64271 | `726c081645152c160f3144cfca5dcd768f50a0c6263db5d84feb6b7e57e784b0` |
