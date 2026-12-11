# Простой калькулятор 🧮
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
z = input("Введите обозначение операции")
if z == "+":
    print(a + b)
elif z == "-":
    print(a - b)
elif z == "*":
    print(a * b)
elif b == 0 and z == "/":
    print("На ноль делить нельзя!")
elif z == "/":
    print(a / b)
else:
    print("Неверная операция")
