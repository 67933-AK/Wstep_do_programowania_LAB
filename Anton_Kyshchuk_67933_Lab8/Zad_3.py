import matplotlib.pyplot as plt

czas = [0, 5, 10, 15, 20, 25, 30, 35, 40]
predkosc = [0, 15, 30, 45, 50, 45, 35, 20, 0]

plt.scatter(czas, predkosc)
plt.title("Prędkość chwilowa pojazdu")
plt.xlabel("Czas (s)")
plt.ylabel("Prędkość (km/h)")
plt.grid(True)
plt.show()