import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import sys

df = pd.read_csv("filtered_data.csv")
features = df.select_dtypes("number").columns
sys.stdout = open("KMeans/player_clusters.csv", "w", encoding="utf-8")

for position in ["DEF", "MID", "FWD"]:
    group = df[df["Position"] == position].copy()
    X = StandardScaler().fit_transform(group[features])

    model = KMeans(n_clusters=3, random_state=42, n_init=10)
    group["Cluster"] = model.fit_predict(X) + 1

    print(f"\n{position}:")
    print(group.sort_values("Cluster")[["Player Name", "Position", "Cluster"]].to_string(index=False))

    print(group.groupby("Cluster")[features].mean().round(2).to_string())
    print("\nPlayers per cluster:")
    print(group["Cluster"].value_counts().sort_index())