# Смешение цветов 🎨
one = input("Введите первый цвет: ")
two = input("Введите второй цвет: ")
if (one == "красный" and two == "синий") or (two == "красный" and one == "синий"):
    print("фиолетовый")
elif (one == "красный" and two == "желтый") or (two == "красный" and one == "желтый"):
    print("оранжевый")
elif (one == "синий" and two == "желтый") or (two == "синий" and one == "желтый"):
    print("зеленый")
elif one == "синий" and two == "синий":
    print("синий")
elif one == "желтый" and two == "желтый":
    print("желтый")
elif one == "красный" and two == "красный":
    print("красный")
else:
    print("ошибка цвета")
