import matplotlib.pyplot as plt

kategorie = ["Elektronika", "Odzież", "Kosmetyki", "Żywność"]
sprzedaz = [120, 80, 60, 140]

plt.pie(sprzedaz, labels=kategorie, autopct="%1.f%%", startangle=90, colors=["skyblue", "lightgreen", "lightcoral", "gold"])
plt.title("Procentowy udział kategorii w sprzedaży")
plt.show()