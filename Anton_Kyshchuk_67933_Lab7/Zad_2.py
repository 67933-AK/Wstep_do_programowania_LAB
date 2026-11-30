import pandas as pd
import os

sciezka = os.path.join(os.path.dirname(__file__), "demografia.csv")

df = pd.read_csv(sciezka, decimal=".", na_values=[".", "NA", "n/a", "NaN"])

index = df["2022"].idxmax()
kraj = df.loc[index, "KRAJE"].strip()
przyrost = df.loc[index, "2022"]

print(f"Kraj z największym przyrostem ludności w 2022 roku: {kraj}")
print(f"Największy przyrost ludności: {przyrost}")