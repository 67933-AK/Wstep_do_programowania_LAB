from datetime import date, datetime

dzisiaj = date.today()
ostatnie_lab = datetime.strptime(input("Podaj datę ostatnich laboratoriów (dd.mm.rrrr): "), "%d.%m.%Y").date()
kolokwium = date(2024, 12, 17)

miesiace = (
    "stycznia", "lutego", "marca", "kwietnia",
    "maja", "czerwca", "lipca", "sierpnia",
    "września", "października", "listopada", "grudnia"
)

dni_od_lab = (dzisiaj - ostatnie_lab).days
dni_do_kolokwium = (kolokwium - dzisiaj).days

print(f"Dzisiaj jest {dzisiaj.day} {miesiace[dzisiaj.month - 1]} {dzisiaj.year}")
print(f"Ostatnie laboratoria: {ostatnie_lab.day} {miesiace[ostatnie_lab.month - 1]} {ostatnie_lab.year}")
print(f"Od ostatnich laboratoriów minęło: {dni_od_lab} dni")

print(f"Data kolokwium: {kolokwium.day} {miesiace[kolokwium.month - 1]} {kolokwium.year}")

if dni_do_kolokwium >= 0:
    print(f"Do kolokwium pozostało: {dni_do_kolokwium} dni")
else:
    print(f"Od kolokwium minęło: {-dni_do_kolokwium} dni")