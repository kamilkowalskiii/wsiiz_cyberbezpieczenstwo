import random
import math

a = int(input("początek przedzialu: "))
b = int(input("koniec przedzialu: "))

lista = []
for i in range(10):
    lista.append(random.randint(a, b))

krotka = tuple(lista)

iloczyn = 1
for liczba in krotka:
    iloczyn = iloczyn * liczba

srednia = math.pow(iloczyn, 1 / 10)

print("krotka:", krotka)
print("srednia:", srednia)
