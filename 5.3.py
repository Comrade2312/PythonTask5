while True:
    word = input("Введите слово ").lower()
    b = word.count("ф")
    print(word)
    if word == "Стоп":
        break
    elif b>=1:
        print("Ого! Это редкое слово!" )
    elif b==0:
        print("Эх, это не очень редкое слово")


