import pandas as pd

studenci = {
    "Nr_albumu": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "Wiek": [22, 21, 24, 23, 25]
}

df = pd.DataFrame(studenci)
print(df)


print("\n--------- A ---------")

print("Studenci z oceną większą niż 4:")
print(df[df["Ocena"] > 4])


print("\n--------- B ---------")

print("Studenci posortowani według wieku:")
print(df.sort_values(by="Wiek"))


print("\n--------- C ---------")

srednia = df.groupby("Ocena")["Wiek"].mean()
print("Średni wiek studentów według ocen:")
print(srednia)


print("\n--------- D ---------")

poprawa = pd.DataFrame({
    "Nr_albumu": [2, 5],
    "Ocena_poprawa": [4.0, 3.5]
})

df = pd.merge(df, poprawa, on="Nr_albumu", how="left")
print(df)


print("\n--------- E ---------")

df.to_csv("studenci.csv", index=False)
print("Dane zapisano do pliku CSV")


print("\n--------- F ---------")

df_wczytany = pd.read_csv("studenci.csv")
print(df_wczytany)

if df.equals(df_wczytany):
    print("Dane zostały wczytane poprawnie")
else:
    print("Błąd wczytywania danych")


print("\n--------- G ---------")

nowy_student = pd.DataFrame({
    "Nr_albumu": [6],
    "Imię": ["Adam"],
    "Nazwisko": ["Kowal"],
    "Ocena": [5.0],
    "Wiek": [22]
})

df = pd.concat([df, nowy_student], ignore_index=True)
print("Lista po dodaniu nowego studenta:")
print(df)


print("\n--------- H ---------")

print(f"Unikalne oceny: {df['Ocena'].unique()}")


print("\n--------- I ---------")

liczba_studentow = len(df[df["Ocena"] == 5])
print(f"Liczba studentów z oceną 5: {liczba_studentow}")