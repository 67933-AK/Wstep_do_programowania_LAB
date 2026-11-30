import pandas as pd

pracownicy = {
    "ID": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000]
}

df = pd.DataFrame(pracownicy)
print(df)


print("\n--------- A ---------")

print("Pracownicy z pensją większą niż 5000 zł:")
print(df[df["Pensja"] > 5000])


print("\n--------- B ---------")

print("Pracownicy posortowani według wieku:")
print(df.sort_values(by="Wiek"))


print("\n--------- C ---------")

srednia = df.groupby("Stanowisko")["Pensja"].mean()
print("Średnia pensja według stanowiska:")
print(srednia)


print("\n--------- D ---------")

awans = pd.DataFrame({
    "ID": [2, 4],
    "Nowe_stanowisko": ["Starszy programista", "Manager"]
})

df = pd.merge(df, awans, on="ID", how="left")
print(df)


print("\n--------- E ---------")

df.to_csv("pracownicy.csv", index=False)
print("Dane zapisano do pliku CSV")


print("\n--------- F ---------")

df_wczytany = pd.read_csv("pracownicy.csv")
print(df_wczytany)

if df.equals(df_wczytany):
    print("Dane zostały wczytane poprawnie")
else:
    print("Błąd wczytywania danych")