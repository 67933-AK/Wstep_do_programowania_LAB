import matplotlib.pyplot as plt

kategorie = ["Elektronika", "Odzież", "Kosmetyki", "Żywność"]
sprzedaz = [120, 80, 60, 140]

plt.bar(kategorie, sprzedaz)
plt.title("Sprzedaż produktów według kategorii")
plt.xlabel("Kategorie")
plt.ylabel("Liczba sprzedanych produktów")
plt.show()