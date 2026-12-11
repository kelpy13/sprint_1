# Цвет кармана рулетки 🎡
m = int(input("Введите число рулетки: "))
if m == 0:
    print("зеленый")
elif (m % 2 == 0 and 1 <= m <= 10) or (m % 2 == 0 and 19 <= m <= 28):
    print("черный")
elif (m % 2 != 0 and 1 <= m <= 10) or (m % 2 != 0 and 19 <= m <= 28):
    print("красный")
elif (m % 2 == 0 and 11 <= m <= 18) or (m % 2 == 0 and 29 <= m <= 36):
    print("красный")
elif (m % 2 != 0 and 11 <= m <= 18) or (m % 2 != 0 and 29 <= m <= 36):
    print("черный")
else:
    print("ошибка ввода")
