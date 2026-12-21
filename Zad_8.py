import numpy as np

macierz = np.random.randint(0, 50, size=(5, 5))
print(macierz)

elementy = macierz[macierz > 20]
print(f"Elementy większe niż 20: {elementy}")
print(f"Liczba elementów większych niż 20: {len(elementy)}")
print(f"Średnia wartość całej tablicy: {macierz.mean():.2f}")