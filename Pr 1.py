
import math


# =========================
# Завдання 1.1
# =========================

def task_1_1():
    a = 5
    b = 8
    c = 3

    sum_squares = a ** 2 + b ** 2 + c ** 2
    average = (a + b + c) / 3
    discriminant = b ** 2 - 4 * a * c
    hypotenuse = math.sqrt(a ** 2 + b ** 2)

    is_triangle = (
        a + b > c and
        a + c > b and
        b + c > a
    )

    print("=== Завдання 1.1 ===")
    print(f"Сума квадратів: {sum_squares:.2f}")
    print(f"Середнє арифметичне: {average:.2f}")
    print(f"Дискримінант: {discriminant:.2f}")
    print(f"Гіпотенуза: {hypotenuse:.2f}")
    print(f"Чи є трикутником: {is_triangle}")


# =========================
# Завдання 1.2
# =========================

def task_1_2():
    raw_value = "25"

    try:
        int_value = int(raw_value)
        float_value = float(raw_value)
        bool_value = bool(raw_value)

        print("\n=== Завдання 1.2 ===")
        print(f"int: {int_value}, тип: {type(int_value)}")
        print(f"float: {float_value}, тип: {type(float_value)}")
        print(f"bool: {bool_value}, тип: {type(bool_value)}")

        name = "Vlada"
        age = 20

        print(f"Ім'я: {name:<10}")
        print(f"Вік: {age:03d}")

        numbers = list(range(1, 6))

        print(f"Список: {numbers}")
        print(f"Довжина: {len(numbers)}")
        print(f"id списку: {id(numbers)}")

    except ValueError:
        print("Помилка перетворення")


# =========================
# Завдання 2.1
# =========================

def classify_grade(score):

    if 90 <= score <= 100:
        return "A"
    elif 82 <= score <= 89:
        return "B"
    elif 74 <= score <= 81:
        return "C"
    elif 64 <= score <= 73:
        return "D"
    elif 60 <= score <= 63:
        return "E"
    elif 35 <= score <= 59:
        return "FX"
    else:
        return "F"


def task_2_1():
    score = 85

    print("\n=== Завдання 2.1 ===")
    print(f"Оцінка: {score}")
    print(f"ЄКТС: {classify_grade(score)}")


# =========================
# Завдання 2.2
# =========================

def triangle_type(a, b, c):

    if a + b <= c or a + c <= b or b + c <= a:
        return "не є трикутником"

    if a == b == c:
        return "рівносторонній"

    elif a == b or a == c or b == c:
        return "рівнобедрений"

    elif abs(a ** 2 + b ** 2 - c ** 2) < 1e-9:
        return "прямокутний"

    else:
        return "різносторонній"


def triangle_area(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))


def task_2_2():
    a, b, c = 3, 4, 5

    print("\n=== Завдання 2.2 ===")
    print(f"Тип: {triangle_type(a, b, c)}")
    print(f"Площа: {triangle_area(a, b, c):.2f}")


# =========================
# Завдання 3.1
# =========================

def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


def harmonic_sum(n):
    total = 0

    for i in range(1, n + 1):
        total += 1 / i

    return total


def multiplication_table(n):

    for i in range(1, n + 1):

        for j in range(1, n + 1):
            print(f"{i*j:4}", end="")

        print()


def task_3_1():
    n = 5

    print("\n=== Завдання 3.1 ===")
    print(f"Факторіал: {factorial(n)}")
    print(f"Гармонічна сума: {harmonic_sum(n):.4f}")
    print("Таблиця множення:")

    multiplication_table(n)


# =========================
# Завдання 3.2
# =========================

def calculator_demo():
    history = []

    expressions = [
        "5 + 2",
        "10 / 5",
        "8 * 3"
    ]

    print("\n=== Завдання 3.2 ===")

    for expr in expressions:

        num1, operator, num2 = expr.split()

        num1 = float(num1)
        num2 = float(num2)

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            result = num1 / num2

        history.append(f"{expr} = {result}")

    for item in history:
        print(item)


task_1_1()
task_1_2()
task_2_1()
task_2_2()
task_3_1()
calculator_demo()
