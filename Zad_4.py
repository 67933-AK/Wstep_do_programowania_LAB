import numpy as np

lista = [128, 64, 32, 16, 8, 4, 2, 1]
wagi = np.array(lista)
liczba_bin = np.random.randint(0, 2, size=8)

def wartosc_liczby_bin(wagi, liczba_bin):
    return (wagi * liczba_bin).sum()

print(f"Wagi: {wagi}")
print(f"Liczba binarna: {liczba_bin}")
print(f"Wartość liczby binarnej w systemie dziesiętnym: {wartosc_liczby_bin(wagi, liczba_bin)}")