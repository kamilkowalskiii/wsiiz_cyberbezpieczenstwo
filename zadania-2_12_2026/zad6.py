import time

sekudny = int(input("podaj liczbe sekund: "))
while sekudny>0:
    print(f"zostalo: {sekudny}")
    time.sleep(1)
    sekudny -=1

print("KONIEC")
