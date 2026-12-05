import sys
import numpy as np
import pandas as pd


input_file = "corrected_data.csv"
output_file = "filtered_data.csv"

df = pd.read_csv(input_file)

df = df[
    (df["Minutes"] > 1000) & (df["Position"].isin(["DEF", "MID", "FWD"]))
].copy()

touches = df["Touches"].replace(0, np.nan)
final_third_passes = df["fThird Passes"].replace(0, np.nan)
average_touches = df["Touches"].mean()

result = df[["Player Name", "Position"]].copy()
result["Touches"] = df["Touches"] / average_touches
result["Clearances Rate"] = df["Clearances"] / touches * 100
result["Dispossessions Rate"] = df["Dispossessed"] / touches * 100
result["Shots Rate"] = df["Shots"] / touches * 100
result["Tackles Rate"] = df["Tackles"] / touches * 100
result["Interceptions/Recoveries Rate"] = (
    (df["Interceptions"] + df["Possession Won"]) / touches * 100
)
result["Progressive Carries Rate"] = (
    df["Progressive Carries"] / touches * 100
)
result["Final-Third Passes Rate"] = (
    df["fThird Passes"] / touches * 100
)
result["Final-Third Pass Success Rate"] = (
    df["Successful fThird Passes"] / final_third_passes * 100
)

result = result.replace([np.inf, -np.inf], np.nan).fillna(0)
result.to_csv(output_file, index=False)

print(f"Saved {len(result)} players to {output_file}")
print(result.head())