w=""
while True:
    s = input("Введите слово ")
    if s == "Stop":
        break
    else:
        w = w + s + " "
print(w)
