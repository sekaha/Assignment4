from pathlib import Path
import numpy as np
import pandas as pd

path = Path("sleep_classifiers/outputs/features")
subjects = []

for file in sorted(path.glob("*_psg_labels.out")):
    sid = file.name.split("_")[0]

    df = pd.DataFrame({
        "activity": np.loadtxt(path / f"{sid}_count_feature.out"),
        "hr_variability": np.loadtxt(path / f"{sid}_hr_feature.out"),
        "time": np.loadtxt(path / f"{sid}_time_feature.out"),
        "cosine": np.loadtxt(path / f"{sid}_cosine_feature.out"),
        "stage": np.loadtxt(file)
    })

    df["subject_id"] = sid
    subjects.append(df)

df = pd.concat(subjects, ignore_index=True)

print(df.head())
print(df.shape)
print(df.isna().sum())
print(df["stage"].value_counts())

df.to_csv("sleep.csv", index=False)