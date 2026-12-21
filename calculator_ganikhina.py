def calculator():
    print("Простой калькулятор")
    print("Доступные операции: +  -  *  /")
    a = float(input("Введите первое число: "))
    op = input("Введите операцию (+, -, *, /): ")
    b = float(input("Введите второе число: "))

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Ошибка: деление на ноль!")
            return
        result = a / b
    else:
        print("Неизвестная операция:", op)
        return

    print("Результат:", result)

calculator()