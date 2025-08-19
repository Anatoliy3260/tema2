import random


def binary_search(sorted_list, target):
    """
    Бинарный поиск в отсортированном списке.
    """
    left = 0
    right = len(sorted_list) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_list[mid] == target:
            return mid
        elif sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def create_and_test_search():
    """
    Создание отсортированного списка и тестирование бинарного поиска.
    """
    print("=== СОЗДАНИЕ СПИСКА И ТЕСТИРОВАНИЕ ПОИСКА ===")
    print()


    random.seed(42)
    sorted_list = sorted([random.randint(1, 1000) for _ in range(100)])

    print("Отсортированный список из 100 случайных чисел:")
    print("Первые 10 элементов:", sorted_list[:10])
    print("Последние 10 элементов:", sorted_list[-10:])
    print(f"Общая длина: {len(sorted_list)} элементов")
    print()


    test_values = [
        sorted_list[0],
        sorted_list[25],
        sorted_list[49],
        sorted_list[75],
        sorted_list[99],
        9999,
        -5
    ]

    print("РЕЗУЛЬТАТЫ ПОИСКА:")
    print("Значение | Индекс | Статус")
    print("---------|--------|--------")

    for value in test_values:
        index = binary_search(sorted_list, value)
        status = "НАЙДЕН" if index != -1 else "НЕ НАЙДЕН"
        print(f"{value:8d} | {index:6d} | {status}")

    print()
    print("ПРОВЕРКА КОРРЕКТНОСТИ:")
    for i, value in enumerate(test_values[:5]):
        index = binary_search(sorted_list, value)
        if index != -1 and sorted_list[index] == value:
            print(f"✓ Значение {value} корректно найдено")
        else:
            print(f"✗ Ошибка: значение {value} не найдено")


if __name__ == "__main__":
    create_and_test_search()