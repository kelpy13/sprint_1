m1 = int(input())  # Три последовательных числа
print(m1)
print(m1 + 1)
print(m1 + 2)

print()

m1 = int(input())  # Сумма трёх чисел
m2 = int(input())
m3 = int(input())
print(m1 + m2 + m3)

print()
monitor = int(input())  # Стоимость покупки 🛒
system = int(input())
keyboard = int(input())
mouse = int(input())
print(3 * (monitor + system + keyboard + mouse))

print()
number = int(input())  # Следующее и предыдущее 🔢
print("Следующее за числом", number, "число:", number + 1)
print("Для числа", number, "предыдущее число:", number - 1)

print()
a = int(input())  # Арифметические операции 👨‍💻
b = int(input())
c = a + b
d = a - b
e = a * b
print(a, "+", b, "=", c)
print(a, "-", b, "=", d)
print(a, "*", b, "=", e)

print()
x = int(input())  # Разделяй и властвуй 👑
print(x, 2 * x, 3 * x, 4 * x, 5 * x, sep="---")
