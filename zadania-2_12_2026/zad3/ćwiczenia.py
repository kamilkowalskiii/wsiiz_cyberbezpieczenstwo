#Możliwa jest zmiana użytkowej nazwy modułu w ramach pliku:
#import statystyka as stat
#Jeśli nie potrzebujemy całego modułu/biblioteki, możemy zaimportować tylko jego fragment:
#from statystyka import średnie
import f_mat

print(f_mat.kwadrat(10))
print(f_mat.szescian(3))
print(f_mat.dodaj(10,5))

from f_mat import kwadrat
print(f_mat.kwadrat(10))
