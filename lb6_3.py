class EverySecondIterator:          #власний клас ітератор

    def __init__(self, data):
        if not isinstance(data, list):
            raise TypeError("Очікується список.")
        self.data = data
        self.index = 0

    def __iter__(self):         #метод
        return self

    def __next__(self):         #метод
        if self.index >= len(self.data):
            raise StopIteration

        value = self.data[self.index]
        self.index += 2

        return value


if __name__ == "__main__":
    user_input = input("Введіть елементи списку через пробіл: ")
    data = user_input.split()

    iterator = EverySecondIterator(data)
    print("Кожен другий елемент:")

    for item in iterator:
        print(item)