import pandas as pd


df = pd.read_csv("data/spotify_churn_dataset.csv")
df["songs_skipped_per_day"] = df["songs_played_per_day"]*df["skip_rate"]
df["songs_full_per_day"] = df["songs_played_per_day"] * (1-df["skip_rate"])

df.to_csv("data/spotify_churn_transformed.csv",index=False)
