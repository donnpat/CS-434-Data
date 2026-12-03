# Hot 100 song mood descriptions

- **Name in loaders:** `hot100-mood`
- **Source:** LLM-Hot100-VA 32k, https://github.com/Soundbendor/llm-hot100-va (Soundbendor lab)
- **License:** CC BY-NC 4.0 (as LLM-Hot100-VA)
- **Cite:** Aamir, J. & Donnelly, P. J. (2026). Addressing Dataset Scarcity in Music Emotion Recognition with LLMs. EvoMUSART 2026, LNCS 16523, pp. 3-20. https://doi.org/10.1007/978-3-032-24350-8_1 (the design LLM-Hot100-VA 32k follows)
- **Used by:** Activities 17-18
- **Built:** 2026-12-03 by `tools/make_hot100_mood.py` (a derived subset; see below)

8,000 Billboard Hot 100 songs (a random sample, seed 434). `description` is GPT-4o-mini's one-paragraph description of the song's mood (the release's "paragraph" method); `valence` and `arousal` are its separate direct ratings from another prompt (0 to 1, steps of 0.1). These are model outputs, not human judgments, and the descriptions are the model's words, not lyrics.

| File | Bytes | SHA-256 |
|---|---|---|
| `hot100-mood.csv` | 5159489 | `16f8df71ab335a68199b564f1afafe2f4853b0748b45ee5d325f83cff058b615` |
