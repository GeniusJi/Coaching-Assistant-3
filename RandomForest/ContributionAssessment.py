import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("epl_player_stats_24_25.csv")

# Keep outfield players with more than 700 minutes
df = df[(df["Minutes"] > 700) & (df["Position"] != "GKP")]

y = df["Position"]

X = df.drop(columns=[
    "Player Name",
    "Club",
    "Nationality",
    "Position"
])

# Convert percentages and other values to numbers
X = X.replace("%", "", regex=True)
X = X.apply(pd.to_numeric, errors="coerce")
X = X.fillna(0)

model = RandomForestClassifier(
    n_estimators=500,
    max_depth=15,
    random_state=42,
    n_jobs=-1
)

model.fit(X, y)

scores = pd.Series(
    model.feature_importances_,
    index=X.columns
).sort_values(ascending=False)

print(f"Players used: {len(df)}\n")

for rank, (stat, score) in enumerate(scores.items(), start=1):
    print(f"{rank:2}. {stat:<30} {score:.2%}")