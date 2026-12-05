import sys,pickle
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else "filtered_data.csv")
features=df.select_dtypes("number").columns
x=df[features]
y=df.Position

model=RandomForestClassifier(
    n_estimators=100,
    max_depth=15,
    min_samples_split=5,
    min_samples_leaf=1,
    random_state=42
)

model.fit(x,y)

with open("random_forest.pkl","wb") as f:
    pickle.dump({"model":model,"features":features.tolist()},f)

print("Saved: random_forest.pkl")