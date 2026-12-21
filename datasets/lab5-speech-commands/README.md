# Speech Commands, 10 words (Lab 5)

- **Name in loaders:** `lab5-speech-commands`
- **Source:** Speech Commands v0.02, https://www.tensorflow.org/datasets/catalog/speech_commands (http://download.tensorflow.org/data/speech_commands_v0.02.tar.gz)
- **License:** CC BY 4.0
- **Cite:** Warden, P. (2018). Speech Commands: A Dataset for Limited-Vocabulary Speech Recognition. arXiv:1804.03209. https://arxiv.org/abs/1804.03209
- **Used by:** Lab 5 (`lab5_tests.download("speech-commands")`)
- **Built:** 2026-12-20 by `lab/lab5/make_data.py` in the course repo (a derived subset; see below)

`speech-commands.csv` (columns `id`, `file`, `label`, `split`), `speech-commands-train.zip` and `speech-commands-valtest.zip` (`audio/<id>.wav`, 16 kHz mono, about 1 second, unchanged from upstream): 3,000 clips of the words yes, no, up, down, left, right, on, off, stop and go. Train (2,000), val (500) and test (500) take 200, 50 and 50 clips of each word from the official train, validation and test lists, so no speaker is in two splits (seed 434); ids are new. **Test labels are left empty**: Lab 5 scores test predictions on Gradescope.

| File | Bytes | SHA-256 |
|---|---|---|
| `speech-commands-train.zip` | 63122420 | `7e60a7292be45e2e117a433ce8f878406a7d225c5a183c311d9d77f4e8e97423` |
| `speech-commands-valtest.zip` | 31596246 | `c1a3e0798051fbafae5c6ecd83ed762df3ad1695cd75d7de50f841f7d4fb7f4e` |
| `speech-commands.csv` | 105270 | `636a62156a592e9b70ae657dca24542a8f498bd6e2f9f5a1adf33f0c21dd5b7d` |
