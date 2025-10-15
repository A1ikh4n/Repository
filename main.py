import time, random
iscn = True
choise = []
a = int(input("Enter your number:  "))

for i in range(1, 20):
    choise.append(i)
b = random.choice(choise)
while iscn:
    if a == b:
        print("Подожди секундочку")
        time.sleep(2)
        print(f"Вы выиграли!!! Загаданное число: {b}")
        iscn = False
        print("Programm is end")
    elif a < b:
        print("Подожди секундочку")
        time.sleep(2)
        print("Больше!")
        a = int(input("Попробуй еще раз: "))
    elif a > b:
        print("Подожди секундочку")
        time.sleep(2)
        print("Меньше!")
        a = int(input("Попробуй еще раз: "))

