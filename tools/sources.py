"""Where each course dataset came from. Only files the W2027 notebooks use (numbered by the W2027 day plan) are kept (plus each
dataset's documentation file). A URL with "#member" names one file inside a zip archive.

 fetch.py downloads these into datasets/<name>/ once;
after that the files in this repo are the source of truth (we never read from upstream in class).

Each entry: name -> dict(title, files={local_name: url}, source, license, citation, used_by).
"""
NOT = "https://raw.githubusercontent.com/jukedeck/nottingham-dataset/0992bb6cd864f6d4b90d6663e08c0ef53ffaa08f/"
UCI = "https://archive.ics.uci.edu/ml/machine-learning-databases/"
UCI_LICENSE = "CC BY 4.0 (UCI Machine Learning Repository)"

DATASETS = {
    "wine": dict(
        title="Wine", source="https://archive.ics.uci.edu/dataset/109/wine", license=UCI_LICENSE,
        citation="Aeberhard, S. & Forina, M. (1992). Wine [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PC7J",
        files={"wine.data": UCI + "wine/wine.data", "wine.names": UCI + "wine/wine.names"},
        used_by="Lecture 11 (also sklearn.datasets.load_wine)"),
    "wdbc": dict(
        title="Breast Cancer Wisconsin (Diagnostic)", source="https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic",
        license=UCI_LICENSE,
        citation="Wolberg, W., Mangasarian, O., Street, N. & Street, W. (1993). Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B",
        files={"wdbc.data": UCI + "breast-cancer-wisconsin/wdbc.data", "wdbc.names": UCI + "breast-cancer-wisconsin/wdbc.names"},
        used_by="Lecture 04"),
    "iris": dict(
        title="Iris", source="https://archive.ics.uci.edu/dataset/53/iris", license=UCI_LICENSE,
        citation="Fisher, R. A. (1936). Iris [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C56C76",
        files={"iris.data": UCI + "iris/iris.data", "iris.names": UCI + "iris/iris.names"},
        used_by="Activity 00, Lecture 13 (others use sklearn.datasets.load_iris, which ships with scikit-learn)"),
    "travel-times": dict(
        title="Travel times (commute log)", source="https://openmv.net/info/travel-times",
        license="openmv.net dataset (Kevin Dunn); free for teaching use; check terms before public release",
        citation="Dunn, K. Travel times [Dataset]. openmv.net. https://openmv.net/info/travel-times",
        files={"travel-times.csv": "https://openmv.net/file/travel-times.csv"},
        used_by="Activity 01"),
    "adult": dict(
        title="Adult (Census Income)", source="https://archive.ics.uci.edu/dataset/2/adult", license=UCI_LICENSE,
        citation="Becker, B. & Kohavi, R. (1996). Adult [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5XW20",
        files={"adult.data": UCI + "adult/adult.data", "adult.names": UCI + "adult/adult.names"},
        used_by="Activity 02"),
    "glass": dict(
        title="Glass Identification", source="https://archive.ics.uci.edu/dataset/42/glass+identification", license=UCI_LICENSE,
        citation="German, B. (1987). Glass Identification [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5WW2P",
        files={"glass.data": UCI + "glass/glass.data", "glass.names": UCI + "glass/glass.names"},
        used_by="Activity 03"),
    "bike-sharing": dict(
        title="Bike Sharing", source="https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset", license=UCI_LICENSE,
        citation="Fanaee-T, H. (2013). Bike Sharing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894",
        files={f: UCI + "00275/Bike-Sharing-Dataset.zip#" + f for f in ["day.csv", "hour.csv", "Readme.txt"]},
        used_by="Activity 04"),
    "spambase": dict(
        title="Spambase", source="https://archive.ics.uci.edu/dataset/94/spambase", license=UCI_LICENSE,
        citation="Hopkins, M., Reeber, E., Forman, G. & Suermondt, J. (1999). Spambase [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C53G6X",
        files={"spambase.data": UCI + "spambase/spambase.data", "spambase.names": UCI + "spambase/spambase.names"},
        used_by="Activity 05"),
    "communities": dict(
        title="Communities and Crime", source="https://archive.ics.uci.edu/dataset/183/communities+and+crime", license=UCI_LICENSE,
        citation="Redmond, M. (2002). Communities and Crime [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C53W3X",
        files={"communities.data": UCI + "communities/communities.data", "communities.names": UCI + "communities/communities.names"},
        used_by="Activity 06"),
    "vehicle": dict(
        title="Statlog (Vehicle Silhouettes)", source="https://archive.ics.uci.edu/dataset/149/statlog+vehicle+silhouettes", license=UCI_LICENSE,
        citation="Mowforth, P. & Shepherd, B. Statlog (Vehicle Silhouettes) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5HG6N",
        files={**{f"xa{c}.dat": UCI + f"statlog/vehicle/xa{c}.dat" for c in "abcdefghi"},
               "vehicle.doc": UCI + "statlog/vehicle/vehicle.doc"},
        used_by="Activity 07"),
    "yeast": dict(
        title="Yeast", source="https://archive.ics.uci.edu/dataset/110/yeast", license=UCI_LICENSE,
        citation="Nakai, K. (1991). Yeast [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5KG68",
        files={"yeast.data": UCI + "yeast/yeast.data", "yeast.names": UCI + "yeast/yeast.names"},
        used_by="Activity 08"),
    "flags": dict(
        title="Flags", source="https://archive.ics.uci.edu/dataset/40/flags", license=UCI_LICENSE,
        citation="Forsyth, R. (1986). Flags [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52C7Z",
        files={"flag.data": UCI + "flags/flag.data", "flag.names": UCI + "flags/flag.names"},
        used_by="Activity 09"),
    "bank-marketing": dict(
        title="Bank Marketing", source="https://archive.ics.uci.edu/dataset/222/bank+marketing", license=UCI_LICENSE,
        citation="Moro, S., Rita, P. & Cortez, P. (2014). Bank Marketing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306",
        files={f: UCI + "00222/bank.zip#" + f for f in ["bank.csv", "bank-names.txt"]},
        used_by="Activity 10 (bank.csv, the 10% sample)"),
    "geo-music": dict(
        title="Geographical Origin of Music", source="https://archive.ics.uci.edu/dataset/315/geographical+original+of+music", license=UCI_LICENSE,
        citation="Zhou, F., Claire, Q. & King, R. D. (2014). Geographical Original of Music [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5VK5D",
        files={f: UCI + "00315/Geographical%20Original%20of%20Music.zip#Geographical Original of Music/" + f
               for f in ["default_features_1059_tracks.txt", "default_plus_chromatic_features_1059_tracks.txt"]},
        used_by="Activities 11, 12"),
    "wall-robot": dict(
        title="Wall-Following Robot Navigation", source="https://archive.ics.uci.edu/dataset/194/wall+following+robot+navigation+data",
        license=UCI_LICENSE,
        citation="Freire, A., Veloso, M. & Barreto, G. (2009). Wall-Following Robot Navigation Data [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C57C8W",
        files={"sensor_readings_24.data": UCI + "00194/sensor_readings_24.data"},
        used_by="Activity 13"),
    "penguins": dict(
        title="Palmer Penguins", source="https://allisonhorst.github.io/palmerpenguins/",
        license="CC0 1.0 (palmerpenguins R package data)",
        citation="Horst, A. M., Hill, A. P. & Gorman, K. B. (2020). palmerpenguins: Palmer Archipelago (Antarctica) penguin data. https://doi.org/10.5281/zenodo.3960218. Data from Gorman, K. B., Williams, T. D. & Fraser, W. R. (2014), PLoS ONE 9(3): e90081.",
        files={"penguins.csv": "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv"},
        used_by="Lectures 00, 02, 12"),
    "auto-mpg": dict(
        title="Auto MPG", source="https://archive.ics.uci.edu/dataset/9/auto+mpg", license=UCI_LICENSE,
        citation="Quinlan, R. (1993). Auto MPG [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5859H",
        files={"auto-mpg.data": UCI + "auto-mpg/auto-mpg.data", "auto-mpg.names": UCI + "auto-mpg/auto-mpg.names"},
        used_by="Lecture 01"),
    "abalone": dict(
        title="Abalone", source="https://archive.ics.uci.edu/dataset/1/abalone", license=UCI_LICENSE,
        citation="Nash, W., Sellers, T., Talbot, S., Cawthorn, A. & Ford, W. (1994). Abalone [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55C7W",
        files={"abalone.data": UCI + "abalone/abalone.data", "abalone.names": UCI + "abalone/abalone.names"},
        used_by="Lecture 03"),
    "heart-disease": dict(
        title="Heart Disease (Cleveland)", source="https://archive.ics.uci.edu/dataset/45/heart+disease", license=UCI_LICENSE,
        citation="Janosi, A., Steinbrunn, W., Pfisterer, M. & Detrano, R. (1989). Heart Disease [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X",
        files={"processed.cleveland.data": UCI + "heart-disease/processed.cleveland.data",
               "heart-disease.names": UCI + "heart-disease/heart-disease.names"},
        used_by="Lecture 05"),
    "seeds": dict(
        title="Seeds", source="https://archive.ics.uci.edu/dataset/236/seeds", license=UCI_LICENSE,
        citation="Charytanowicz, M., Niewczas, J., Kulczycki, P., Kowalski, P. & Lukasik, S. (2010). Seeds [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5H30K",
        files={"seeds_dataset.txt": UCI + "00236/seeds_dataset.txt"},
        used_by="Lecture 08"),
    "zoo": dict(
        title="Zoo", source="https://archive.ics.uci.edu/dataset/111/zoo", license=UCI_LICENSE,
        citation="Forsyth, R. (1990). Zoo [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5R59V",
        files={"zoo.data": UCI + "zoo/zoo.data", "zoo.names": UCI + "zoo/zoo.names"},
        used_by="Lecture 09"),
    "wine-quality": dict(
        title="Wine Quality (red)", source="https://archive.ics.uci.edu/dataset/186/wine+quality", license=UCI_LICENSE,
        citation="Cortez, P., Cerdeira, A., Almeida, F., Matos, T. & Reis, J. (2009). Wine Quality [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C56S3T",
        files={"winequality-red.csv": UCI + "wine-quality/winequality-red.csv", "winequality.names": UCI + "wine-quality/winequality.names"},
        used_by="Lecture 10"),
    "sms-spam": dict(
        title="SMS Spam Collection", source="https://archive.ics.uci.edu/dataset/228/sms+spam+collection",
        license=UCI_LICENSE,
        citation="Almeida, T. & Hidalgo, J. (2011). SMS Spam Collection [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CC84",
        files={f: UCI + "00228/smsspamcollection.zip#" + f for f in ["SMSSpamCollection", "readme"]},
        used_by="Lectures 17-18"),
    "mnist": dict(
        title="MNIST handwritten digits", source="http://yann.lecun.com/exdb/mnist/ (mirror used by torchvision)",
        license="CC BY-SA 3.0 (as distributed by LeCun, Cortes & Burges)",
        citation="LeCun, Y., Cortes, C. & Burges, C. J. C. (1998). The MNIST database of handwritten digits.",
        files={f: "https://ossci-datasets.s3.amazonaws.com/mnist/" + f for f in
               ["train-images-idx3-ubyte.gz", "train-labels-idx1-ubyte.gz",
                "t10k-images-idx3-ubyte.gz", "t10k-labels-idx1-ubyte.gz"]},
        used_by="Lecture 15 (cs434.load_mnist())"),
    "dry-bean": dict(
        title="Dry Bean", source="https://archive.ics.uci.edu/dataset/602/dry+bean+dataset", license=UCI_LICENSE,
        citation="Koklu, M. & Ozkan, I. A. (2020). Multiclass classification of dry beans using computer vision and machine learning techniques. Computers and Electronics in Agriculture, 174, 105507. https://doi.org/10.1016/j.compag.2020.105507",
        files={f: "https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip#DryBeanDataset/" + f
               for f in ["Dry_Bean_Dataset.arff", "Dry_Bean_Dataset.txt"]},
        used_by="Activity 14"),
    "nottingham": dict(
        title="Nottingham Music Database (cleaned ABC)", source="https://github.com/jukedeck/nottingham-dataset (commit 0992bb6)",
        license="GPL-3.0 (LICENSE.md, as distributed by Jukedeck)",
        citation="Foxley, E. Nottingham Music Database; cleaned ABC version by Jukedeck (2016), https://github.com/jukedeck/nottingham-dataset",
        files={**{f"{n}.abc": NOT + f"ABC_cleaned/{n}.abc" for n in ['ashover', 'hpps', 'jigs', 'morris', 'playford', 'reelsa-c', 'reelsd-g', 'reelsh-l', 'reelsm-q', 'reelsr-t', 'reelsu-z', 'slip', 'waltzes', 'xmas']},
               "LICENSE.md": NOT + "LICENSE.md", "upstream-README.md": NOT + "README.md"},
        used_by="Activity 16"),
    "bumblebees": dict(
        title="US bumblebees, four species (128 x 128 photos)", built_by="tools/make_bees.py",
        source="iNaturalist research-grade observations of Bombus in the US, harvested 2026-12-01 (Soundbendor lab copy)",
        license="Per photo, as listed in photos.csv: CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA (no ND photos). Credit each photographer as in photos.csv",
        citation="iNaturalist contributors (2026). iNaturalist research-grade observations, https://www.inaturalist.org. Photographers credited per photo in photos.csv",
        about=("4,000 photos, 1,000 for each of four US species with different color patterns: *Bombus fervidus* "
               "(golden northern), *impatiens* (common eastern), *melanopygus* (black-tailed) and *ternarius* "
               "(tricolored). One photo per observation (its first), center-cropped to a square, resized to 128 x 128 "
               "and stored as JPEG (quality 90). `bumblebees-128.npz` holds `jpeg` (all photos' bytes, concatenated), "
               "`offsets` (where each photo starts and ends), `y` (species index) and `species` (names, alphabetical). "
               "Load it with `cs434.load_bees()`, which decodes the photos into a (4000, 128, 128, 3) uint8 array. "
               "`photos.csv` lists each photo's observation, license and attribution, in the same order."),
        used_by="Activity 15 (cs434.load_bees())"),
    "hot100-mood": dict(
        title="Hot 100 song mood descriptions", built_by="tools/make_hot100_mood.py",
        source="LLM-Hot100-VA 32k, https://github.com/Soundbendor/llm-hot100-va (Soundbendor lab)",
        license="CC BY-NC 4.0 (as LLM-Hot100-VA)",
        citation="Aamir, J. & Donnelly, P. J. (2026). Addressing Dataset Scarcity in Music Emotion Recognition with LLMs. EvoMUSART 2026, LNCS 16523, pp. 3-20. https://doi.org/10.1007/978-3-032-24350-8_1 (the design LLM-Hot100-VA 32k follows)",
        about=("8,000 Billboard Hot 100 songs (a random sample, seed 434). `description` is GPT-4o-mini's one-paragraph "
               "description of the song's mood (the release's \"paragraph\" method); `valence` and `arousal` are its "
               "separate direct ratings from another prompt (0 to 1, steps of 0.1). These are model outputs, not human "
               "judgments, and the descriptions are the model's words, not lyrics."),
        used_by="Activities 17-18"),
    "nyphil-programs": dict(
        title="New York Philharmonic concert programs (Lab 1)",
        built_by="lab/lab1/make_data.py", built_in="the course repo",
        source="New York Philharmonic Performance History, https://github.com/nyphilarchive/PerformanceHistory "
               "(commit c3d7132, downloaded 2026-11-25)",
        license="CC0 1.0 (public domain dedication, New York Philharmonic Leon Levy Digital Archives)",
        citation="New York Philharmonic Leon Levy Digital Archives. Performance History [Dataset]. "
                 "https://github.com/nyphilarchive/PerformanceHistory",
        about=("`lab1-train.json.gz`: 12,000 of the 15,083 programs, chosen at random (seed 434), exactly as published "
               "(the upstream `{\"programs\": [...]}` layout, in upstream order). `lab1-messy-sample.json`: 300 of "
               "those programs with text and times deliberately roughed up (letter case, extra spaces, other time "
               "formats, a few missing times and conductors) and with program ids, seasons and dates removed; "
               "`train_index` gives each one's position in the training file. Another 3,000 programs, roughed up "
               "the same way, are kept back for grading and are not in this repo."),
        used_by="Lab 1"),
    "speech-digits": dict(
        title="Spoken digits as MFCC features (Lab 4)",
        built_by="lab/lab4/make_data.py", built_in="the course repo",
        source="Speech Commands v0.02, https://www.tensorflow.org/datasets/catalog/speech_commands "
               "(http://download.tensorflow.org/data/speech_commands_v0.02.tar.gz)",
        license="CC BY 4.0",
        citation="Warden, P. (2018). Speech Commands: A Dataset for Limited-Vocabulary Speech Recognition. "
                 "arXiv:1804.03209. https://arxiv.org/abs/1804.03209",
        about=("`lab4-train.npz`: 8,000 recordings of the words zero to nine (800 each, seed 434) by 1,773 speakers "
               "from the official training split. `X` (8000, 260) float32 is 13 MFCCs x 20 time steps per word "
               "(silence trimmed with top_db 30, n_fft 512, 10 ms hop, 40 mel bands, frames resampled to 20; "
               "row-major, so `X[i].reshape(13, 20)`); `y` is the digit; `speaker` is a short hash of the upstream "
               "speaker id. 2,000 recordings by 233 speakers from the official test split are kept back for "
               "grading and are not in this repo. No audio is included."),
        used_by="Lab 4"),
    "oregon-rivers": dict(
        title="Daily flow and weather for 30 Oregon rivers (Lab 2)",
        built_by="lab/lab2/make_data.py", built_in="the course repo",
        source="USGS stream gauge records (USGS Water Data APIs) and ERA5 reanalysis via Open-Meteo, as gathered by "
               "the Soundbendor lab's River Forecasting app",
        license="USGS data: public domain (U.S. Government work). ERA5: CC BY 4.0 (Copernicus Climate Change Service)",
        citation="U.S. Geological Survey, National Water Information System, https://waterdata.usgs.gov. "
                 "Hersbach, H. et al. (2020). The ERA5 global reanalysis. Quarterly Journal of the Royal "
                 "Meteorological Society, 146, 1999-2049. https://doi.org/10.1002/qj.3803 (contains modified "
                 "Copernicus Climate Change Service information)",
        about=("`lab2-train.csv`: 36,000 random river-days (seed 434) from 2021-02-01 to 2024-12-31 for 30 Oregon "
               "gauges (tier A, at least 98% of hours present, spread over basin sizes from 11 to 7,600 square "
               "miles). Flow is the mean of the hourly values on each Pacific calendar day (at least 20 hours); "
               "weather is ERA5 averaged over each basin's sites (weighted by basin share). Columns: river, date, "
               "basin_mi2, flow, flow_lag1, flow_lag2, flow_7d, precip_mm, precip_3d, precip_7d, precip_30d, "
               "temp_c, temp_max_c, snow_m, snow_change_m, radiation_wm2, soil_moisture, doy, and the targets "
               "flow_tomorrow and surge (flow_tomorrow >= 1.2 x flow). 8,000 river-days from 2025-2026 are kept "
               "back for grading and are not in this repo."),
        used_by="Lab 2"),
    "urban-sounds": dict(
        title="Audio features of UrbanSound8K clips (Lab 3)",
        built_by="lab/lab3/make_data.py", built_in="the course repo",
        source="UrbanSound8K (Salamon, Jacoby and Bello, 2014), https://urbansounddataset.weebly.com/urbansound8k.html; "
               "the clips come from Freesound (credits in FREESOUNDCREDITS.txt)",
        license="CC BY-NC 3.0 (non-commercial use, with attribution), as UrbanSound8K is licensed",
        citation="J. Salamon, C. Jacoby and J. P. Bello. A Dataset and Taxonomy for Urban Sound Research. 22nd ACM "
                 "International Conference on Multimedia, Orlando, USA, 2014. https://doi.org/10.1145/2647868.2655045",
        about=("`lab3-train.csv`: 90 audio features for 7,000 clips (up to 4 s each) from the official folds 1-8, "
               "drawn at random (seed 434), with columns fold, source (the Freesound recording a clip was cut from) "
               "and label (10 classes: air_conditioner, car_horn, children_playing, dog_bark, drilling, "
               "engine_idling, gun_shot, jackhammer, siren, street_music). Features are computed with librosa 0.11 "
               "at 22,050 Hz: the mean and standard deviation over time of 20 MFCCs, their deltas, and the spectral "
               "centroid, bandwidth, rolloff, zero-crossing rate and RMS energy. No audio is included. Clips from "
               "folds 9-10 are kept back for grading and are not in this repo. Keep the official folds: clips cut "
               "from one recording share a fold, and mixing folds inflates scores."),
        used_by="Lab 3"),
}
