import random
n=0
p=0
print("МАТЕША ДЛЯ ДЕТЕЙ")
while True:
    a = random.randint(1,10)
    b = random.randint(1, 10)
    o=a+b
    print(a, "+", b)
    otv = int(input("Введи ответ!"))
    if otv == "Стоп":
        break
    elif otv == o:
        print("Правильно!")
        p=p+1
    elif otv != o:
        print("Ответ неверный")
        n = n+1
        if n == 3:
            print("Игра окончена. Правильных ответов: ", p)
            break