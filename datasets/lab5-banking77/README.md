# Banking77 intents (Lab 5)

- **Name in loaders:** `lab5-banking77`
- **Source:** PolyAI, https://huggingface.co/datasets/PolyAI/banking77 (https://github.com/PolyAI-LDN/task-specific-datasets)
- **License:** CC BY 4.0 (dataset card tag `license:cc-by-4.0`)
- **Cite:** Casanueva, I., Temcinas, T., Gerz, D., Henderson, M., and Vulic, I. (2020). Efficient Intent Detection with Dual Sentence Encoders. Proceedings of the 2nd Workshop on NLP for ConvAI. https://arxiv.org/abs/2003.04807
- **Used by:** Lab 5 (`lab5_tests.download("banking77")`)
- **Built:** 2026-12-20 by `lab/lab5/make_data.py` in the course repo (a derived subset; see below)

`banking77.csv` (columns `id`, `text`, `label`, `split`): 12,500 online-banking customer questions, each labeled with one of 77 intents (label names as in the upstream card). Changes: repeated texts were dropped (case and spacing ignored) so no question sits in two splits; train (8,000) and val (1,500) were drawn from the official train split, and test (3,000) from the official test split (seed 434); ids are new. **Test labels are left empty**: Lab 5 scores test predictions on Gradescope.

| File | Bytes | SHA-256 |
|---|---|---|
| `banking77.csv` | 1149955 | `2cf2b9afdf07a249da41967228b9a5cdda6435a4f4f105f6bc5b8aa68aa96fba` |
