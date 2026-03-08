while True:
    op = input("Операция (+, -, *, /) или 'q' для выхода: ")
    if op == 'q': break
    if op in ('+', '-', '*', '/'):
        try:
            a = float(input("Первое число: "))
            b = float(input("Второе число: "))
            if op == '+': print("Итог:", a + b)
            elif op == '-': print("Итог:", a - b)
            elif op == '*': print("Итог:", a * b)
            elif op == '/': print("Итог:", a / b if b != 0 else "Деление на ноль!")
        except ValueError: 
            print("Пожалуйста,Идите нахуй!!!!")
    else: 
        print("Леха хочет покурить!")
