import datetime

dzisiaj = datetime.date.today()
ostatnie_lab = datetime.date(2026, 11, 25)
kolokwium = datetime.date(2026, 12, 17)#zmienilem bo stara data tu byla

miesiace = {
    1: "stycznia",
    2: "lutego",
    3: "marca",
    4: "kwietnia",
    5: "maja",
    6: "czerwca",
    7: "lipca",
    8: "sierpnia",
    9: "września",
    10: "października",
    11: "listopada",
    12: "grudnia",
}

roznica = (dzisiaj - ostatnie_lab).days
dni_do_kolokwium = (kolokwium - dzisiaj).days

print(f"Dzisiaj jest {dzisiaj.day} {miesiace[dzisiaj.month]} {dzisiaj.year} r.")
print(
    f"Od ostatnich laboratoriów ({ostatnie_lab.day} {miesiace[ostatnie_lab.month]} {ostatnie_lab.year} r.) upłynęło: {roznica} dni."
)
print(
    f"Do kolokwium ({kolokwium.day} {miesiace[kolokwium.month]} {kolokwium.year} r.) pozostało: {dni_do_kolokwium} dni."
)

