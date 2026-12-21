import numpy as np

print("\n--------- A ---------")

tablica = np.zeros((3, 3), dtype=int)
tablica[2, :] = 1
print(tablica)


print("\n--------- B ---------")

tablica = np.zeros((3, 3), dtype=int)
tablica[1:, 1] = 1
print(tablica)


print("\n--------- C ---------")

tablica = np.zeros((3, 3), dtype=int)
tablica[1:, :] = 1
print(tablica)


print("\n--------- D ---------")

tablica = np.zeros((3, 3), dtype=int)
tablica[:2, 0] = 1
tablica[:2, 2] = 1
print(tablica)


print("\n--------- E ---------")

tablica = np.zeros((3, 3), dtype=int)
tablica[1:, 1:] = 1
print(tablica)