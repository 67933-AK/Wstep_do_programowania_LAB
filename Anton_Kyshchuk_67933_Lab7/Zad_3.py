import pandas as pd
import os

sciezka = os.path.join(os.path.dirname(__file__), "demografia.csv")

df = pd.read_csv(sciezka, decimal=".", na_values=[".", "NA", "n/a", "NaN"])

maksimum = df.drop(columns=["KRAJE"]).max()

rok = maksimum.idxmax()
index = df[rok].idxmax()

kraj = df.loc[index, "KRAJE"].strip()
przyrost = df.loc[index, rok]

print(f"Kraj z największym przyrostem ludności: {kraj}")
print(f"Rok: {rok}")
print(f"Największy przyrost ludności: {przyrost}")