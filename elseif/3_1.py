# Гонка Зума и Флэша ⚡
n = int(input("Скорость Зума: "))
k = int(input("Скорость Флэша: "))
if n > k:
    print("NO")
elif n < k:
    print("YES")
else:
    print("Don't know")
