def recursive_sum(numbers):

    try:
        if not isinstance(numbers, list):
            raise TypeError("Очікується список.")

        if len(numbers) == 0:
            return 0

        if not isinstance(numbers[0], (int, float)):
            raise ValueError("У списку присутній нечисловий елемент.")

        return numbers[0] + recursive_sum(numbers[1:])          #рекурсія

    except Exception as error:
        print("Помилка:", error)
        return 0


if __name__ == "__main__":
    user_input = input("Введіть числа для суми (через пробіл): ")
    try:        #обробка помилок
        numbers = [float(x) for x in user_input.split()]
        print("Список:", numbers)
        print("Рекурсивна сума:", recursive_sum(numbers))
    except ValueError:
        print("Помилка: введіть лише числа.")