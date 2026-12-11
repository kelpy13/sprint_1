# Соотношение
num0 = int(input("Введите четырехзначное число: "))
num1 = num0 // 1000
num2 = (num0 % 1000) // 100
num3 = (num0 % 1000) % 100 // 10
num4 = num0 - (1000 * num1 + 100 * num2 + 10 * num3)
if num1 + num4 == num2 - num3:
    print("Да")
else:
    print("Нет")
