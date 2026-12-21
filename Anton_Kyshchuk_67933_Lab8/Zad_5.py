import numpy as np

macierz = np.random.randint(0, 10, size=(5, 5))
print(macierz)

print(f"Największy element: {macierz.max()}")
print(f"Najmniejszy element: {macierz.min()}")

print(f"Największe elementy w wierszach: {macierz.max(axis=1)}")
print(f"Największe elementy w kolumnach: {macierz.max(axis=0)}")
print(f"Suma wartości w wierszach: {macierz.sum(axis=1)}")