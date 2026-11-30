import time

czas = int(input("Podaj liczbę sekund: "))

while czas > 0:
    print(f"Pozostało sekund: {czas}")
    time.sleep(1)
    czas -= 1

print("Koniec czasu!")