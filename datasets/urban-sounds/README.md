# Audio features of UrbanSound8K clips (Lab 3)

- **Name in loaders:** `urban-sounds`
- **Source:** UrbanSound8K (Salamon, Jacoby and Bello, 2014), https://urbansounddataset.weebly.com/urbansound8k.html; the clips come from Freesound (credits in FREESOUNDCREDITS.txt)
- **License:** CC BY-NC 3.0 (non-commercial use, with attribution), as UrbanSound8K is licensed
- **Cite:** J. Salamon, C. Jacoby and J. P. Bello. A Dataset and Taxonomy for Urban Sound Research. 22nd ACM International Conference on Multimedia, Orlando, USA, 2014. https://doi.org/10.1145/2647868.2655045
- **Used by:** Lab 3
- **Built:** 2026-12-03 by `lab/lab3/make_data.py` in the course repo (a derived subset; see below)

`lab3-train.csv`: 90 audio features for 7,000 clips (up to 4 s each) from the official folds 1-8, drawn at random (seed 434), with columns fold, source (the Freesound recording a clip was cut from) and label (10 classes: air_conditioner, car_horn, children_playing, dog_bark, drilling, engine_idling, gun_shot, jackhammer, siren, street_music). Features are computed with librosa 0.11 at 22,050 Hz: the mean and standard deviation over time of 20 MFCCs, their deltas, and the spectral centroid, bandwidth, rolloff, zero-crossing rate and RMS energy. No audio is included. Clips from folds 9-10 are kept back for grading and are not in this repo. Keep the official folds: clips cut from one recording share a fold, and mixing folds inflates scores.

| File | Bytes | SHA-256 |
|---|---|---|
| `FREESOUNDCREDITS.txt` | 26155 | `aaee9fbc47f256da4d17b6a371b98687272c0bd42c81fa7d36ed4035cb12bd77` |
| `lab3-train.csv` | 5403076 | `2ba98fc2938edd8ec82c51e496970eab909ecc7d1e5e0de2a5f3243c3fd3a99d` |
