def even_numbers_up_to(n):

    if not isinstance(n, int):
        raise TypeError("N має бути цілим числом.")

    for number in range(0, n + 1):
        if number % 2 == 0:
            yield number


if __name__ == "__main__":
    try:
        n = int(input("Введіть число N: "))
        print("Парні числа від 0 до", n, ":")

        for num in even_numbers_up_to(n):
            print(num, end=" ")

    except ValueError:
        print("Помилка: введіть ціле число.")