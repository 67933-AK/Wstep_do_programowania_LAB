import pandas as pd
import os

sciezka = os.path.join(os.path.dirname(__file__), "demografia.csv")

df = pd.read_csv(sciezka, decimal=".", na_values=[".", "NA", "n/a", "NaN"])

print(df.to_string())