import keyword

slowa = ["for", "print", "break", "done", "bad"]

for slowo in slowa:
    print(f"Czy '{slowo}' jest słowem kluczowym: {keyword.iskeyword(slowo)}")