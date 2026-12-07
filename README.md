# CSE 242 - Assignment 4
David Sommerfield

## Data

The experiments use `sleep.csv`, a preprocessed dataset of wearable activity, heart rate variability and PSG sleep stages from 31 subjects. Put the csv in the same directory as the python script.

Data can be re-downloaded here: https://physionet.org/content/sleep-accel/1.0.0/ but I performed the preprocessing outlined here https://github.com/ojwalch/sleep_accel to create the csv included. 

## Running

Using Python 3, install the dependancies and run:

```bash
pip install numpy pandas matplotlib scikit-learn
python hw4.py
```

## Output

The script compares K-means and GMM using ARI and silhouette scores and displays an elbow plot. It also tests an RBF SVM with clean, noisy and KNN-repaired labels, printing accuracy, macro F1 and label repair statistics.

The niose generation uses seed 42, but some of the other random operations dont have a fixed seed so results may vary a bit. K-means may take a while since I implemented it with loops.

# AI Acknowledgement
I used AI a lot to help with voice to text dictation and via that it does quiet a bit of the work itself. I did do my best to understand everything and manually type a fair bit. You'll notice this from the suboptimal np code, but I wanted to better conceptually understand the code rather than have it perform exceptionally well with broadcasted np.