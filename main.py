import argparse
import sys
from datetime import datetime
from math import isqrt
from pathlib import Path


# Журнал находится в папке программы, независимо от места запуска.
LOG_FILE = Path(__file__).with_name("errors.log")


class ArgumentParser(argparse.ArgumentParser):
    # Передаём ошибки аргументов в общий try-except вместо немедленного выхода.
    def error(self, message):
        raise ValueError(message)


def write_error(error, operation):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"[{date}] {type(error).__name__}:\n")
            file.write(f"{error}\n")
            file.write(f"Message: {operation}\n\n")
    except OSError as log_error:
        print("Не удалось записать журнал ошибок:", log_error, file=sys.stderr)


def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def analyze_number(number, prime=False, even=False, square=False, full=False):
    print(f"\nВаше число: {number}")

    if full:
        if number > 0:
            print("Знак: положительное")
        elif number < 0:
            print("Знак: отрицательное")
        else:
            print("Знак: ноль")

    if full or even:
        if number % 2 == 0:
            print("Чётное: да")
        else:
            print("Чётное: нет")

    if full:
        if number % 3 == 0:
            print("Делится на 3: да")
        else:
            print("Делится на 3: нет")

        if number % 5 == 0:
            print("Делится на 5: да")
        else:
            print("Делится на 5: нет")

    if full or prime:
        if is_prime(number):
            print("Простое: да")
        else:
            print("Простое: нет")

    if full:
        print("Количество цифр:", len(str(abs(number))))

    if full or square:
        if number < 0:
            print("Полный квадрат: нет")
        else:
            root = isqrt(number)

            if root * root == number:
                print("Полный квадрат: да")
            else:
                print("Полный квадрат: нет")


def interactive_mode():
    while True:
        try:
            number = int(input("Введите целое число: "))
        except ValueError as error:
            write_error(error, "Ввод целого числа в интерактивном режиме")
            print("Ошибка: введите целое число.")
            continue

        analyze_number(number, full=True)

        while True:
            answer = input(
                "\nПроверить ещё одно число? (да/нет): "
            ).strip().lower()

            if answer == "да" or answer == "нет":
                break

            try:
                raise ValueError("Ответ должен быть «да» или «нет».")
            except ValueError as error:
                write_error(error, "Выбор продолжения анализа")
                print(error)

        if answer == "нет":
            print("Работа программы завершена.")
            break

        print()


def main():
    parser = ArgumentParser(
        description="Проверка характеристик целого числа. Без аргументов — ручной ввод.",
        allow_abbrev=False,
    )
    parser.add_argument("number", type=int, help="целое число для анализа")
    parser.add_argument("--prime", action="store_true", help="проверить простоту")
    parser.add_argument("--even", action="store_true", help="проверить чётность")
    parser.add_argument("--square", action="store_true", help="проверить полный квадрат")
    parser.add_argument("--all", action="store_true", help="выполнить полный анализ")

    operation = "Запуск программы"
    try:
        if len(sys.argv) == 1:
            operation = "Ввод данных в интерактивном режиме"
            interactive_mode()
        else:
            operation = "Разбор аргументов командной строки"
            args = parser.parse_args()
            operation = f"Анализ числа {args.number}"
            full = args.all or not (args.prime or args.even or args.square)
            analyze_number(args.number, args.prime, args.even, args.square, full)
        return 0
    except (ValueError, OSError, EOFError) as error:
        write_error(error, operation)
        print("Ошибка:", error, file=sys.stderr)
        print("Проверьте данные. Справка: python main.py --help", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nРабота программы остановлена пользователем.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
