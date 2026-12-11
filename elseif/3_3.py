# Серединное значение
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))
if a > b > c or a < b < c:
    print(b)
elif b > a > c or b < a < c:
    print(a)
elif b > c > a or b < c < a:
    print(c)
