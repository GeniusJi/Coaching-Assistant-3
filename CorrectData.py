import pandas as pd

df=pd.read_csv("filtered_data.csv")
fwds=[
    "Bukayo Saka","Gabriel Martinelli","Leandro Trossard",
    "Leon Bailey","Marcus Rashford","Antoine Semenyo",
    "Bryan Mbeumo","Kevin Schade","Simon Adingra","Yankuba Minteh",
    "Jadon Sancho","Noni Madueke","Pedro Neto","Adama Traoré",
    "Stephy Mavididi","Luis Díaz","Mohamed Salah","Jérémy Doku",
    "Anthony Gordon","Harvey Barnes","Jacob Murphy","Anthony Elanga",
    "Callum Hudson-Odoi","Kamaldeen Sulemana","Brennan Johnson",
    "Son Heung-Min","Jarrod Bowen"
]
df.loc[df["Player Name"].isin(fwds)&df["Position"].eq("MID"),"Position"]="FWD"
df.to_csv("filtered_data.csv",index=False)