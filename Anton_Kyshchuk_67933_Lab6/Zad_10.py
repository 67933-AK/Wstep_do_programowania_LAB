import random

a = int(input("Podaj początek przedziału: "))
b = int(input("Podaj koniec przedziału: "))

if a > 0 and b >= a:
    lista = []

    for i in range(10):
        lista.append(random.randint(a, b))

    moja_krotka = tuple(lista)
    print(f"Wylosowana krotka: {moja_krotka}")

    iloczyn = 1

    for liczba in moja_krotka:
        iloczyn *= liczba

    srednia = iloczyn ** (1 / len(moja_krotka))
    print(f"Średnia geometryczna wynosi: {srednia:.2f}")
else:
    print("Nieprawidłowe dane")