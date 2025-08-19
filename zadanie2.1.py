def binary_search(sorted_list, target):
    """
    Бинарный поиск в отсортированном списке.

    Args:
        sorted_list: отсортированный список
        target: искомое значение

    Returns:
        int: индекс элемента или -1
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


# Тестирование
if __name__ == "__main__":
    test_list = [1, 3, 5, 7, 9, 11, 13, 15]
    print("Тестовый список:", test_list)
    print("Поиск 7:", binary_search(test_list, 7))
    print("Поиск 10:", binary_search(test_list, 10))
    print("Поиск 15:", binary_search(test_list, 15))