import random

print("\n--------- A ---------")

liczba = random.randint(1, 100)
print(f"Twoja szczęśliwa liczba: {liczba}")


print("\n--------- B ---------")

roczniki = [2003, 2002, 2003, 2004, 2005, 2005, 2006, 2004, 2003, 2004, 2005, 2005, 2002, 2003, 2004, 2005, 2005, 2006, 2003]

rocznik = random.choice(roczniki)
print(f"Szczęśliwy rocznik: {rocznik}")
