import numpy as np

macierz = np.zeros((5, 5), dtype=int)
macierz[0, :] = 1
macierz[-1, :] = 1
macierz[:, 0] = 1
macierz[:, -1] = 1

def zamien_liczby(macierz):
    return 1 - macierz

print("Macierz początkowa:")
print(macierz)

print("Macierz po zamianie zer na jedynki i odwrotnie:")
print(zamien_liczby(macierz))