# Spoken digits as MFCC features (Lab 4)

- **Name in loaders:** `speech-digits`
- **Source:** Speech Commands v0.02, https://www.tensorflow.org/datasets/catalog/speech_commands (http://download.tensorflow.org/data/speech_commands_v0.02.tar.gz)
- **License:** CC BY 4.0
- **Cite:** Warden, P. (2018). Speech Commands: A Dataset for Limited-Vocabulary Speech Recognition. arXiv:1804.03209. https://arxiv.org/abs/1804.03209
- **Used by:** Lab 4
- **Built:** 2026-12-03 by `lab/lab4/make_data.py` in the course repo (a derived subset; see below)

`lab4-train.npz`: 8,000 recordings of the words zero to nine (800 each, seed 434) by 1,773 speakers from the official training split. `X` (8000, 260) float32 is 13 MFCCs x 20 time steps per word (silence trimmed with top_db 30, n_fft 512, 10 ms hop, 40 mel bands, frames resampled to 20; row-major, so `X[i].reshape(13, 20)`); `y` is the digit; `speaker` is a short hash of the upstream speaker id. 2,000 recordings by 233 speakers from the official test split are kept back for grading and are not in this repo. No audio is included.

| File | Bytes | SHA-256 |
|---|---|---|
| `lab4-train.npz` | 7852429 | `5d817ba55a1143b3c0506d0233b986ba3b1ed0fa08b10e59d350269346718563` |
