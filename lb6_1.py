def get_negative_indices(numbers): 
    try:
        if not isinstance(numbers, list):                   #розгалуження
            raise TypeError("Очікується список чисел.")

        for elem in numbers:            #цикл
            if not isinstance(elem, (int, float)):          #розгалуження
                raise ValueError("У списку є нечислові значення.")

        return [i for i, v in enumerate(numbers) if v < 0]          #comprehensions 

    except Exception as error:
        print("Помилка:", error)
        return []

if __name__ == "__main__":
    try:        #обробка помилок
        user_input = input("Введіть числа через пробіл: ")

        #преобразовуєм у список чисел
        numbers = [float(x) for x in user_input.split()]

        print("Список:", numbers)
        print("Індекси від’ємних:", get_negative_indices(numbers))
    except ValueError:
        print("Помилка: введіть лише числа.")