import random
import time
import matplotlib.pyplot as plt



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



def linear_search(arr, target):
    """
    Линейный поиск для сравнения производительности.
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1



def compare_performance():
    """
    Сравнение времени выполнения бинарного и линейного поиска.
    """
    print("=== СРАВНЕНИЕ ПРОИЗВОДИТЕЛЬНОСТИ ПОИСКА ===")
    print()


    sizes = [100, 500, 1000, 5000, 10000, 50000]
    binary_times = []
    linear_times = []

    print("Измерение времени выполнения:")
    print("Размер | Бинарный поиск | Линейный поиск")
    print("------|---------------|---------------")

    for size in sizes:

        test_list = sorted([random.randint(1, size * 10) for _ in range(size)])
        target = test_list[size // 2]


        start_time = time.time()
        for _ in range(1000):
            binary_search(test_list, target)
        binary_time = (time.time() - start_time) / 1000
        binary_times.append(binary_time)


        start_time = time.time()
        for _ in range(10):
            linear_search(test_list, target)
        linear_time = (time.time() - start_time) / 10
        linear_times.append(linear_time)

        print(f"{size:5d} | {binary_time:.8f} сек | {linear_time:.8f} сек")


    plt.figure(figsize=(12, 8))
    plt.plot(sizes, binary_times, 'b-o', label='Бинарный поиск', linewidth=2, markersize=8)
    plt.plot(sizes, linear_times, 'r-o', label='Линейный поиск', linewidth=2, markersize=8)
    plt.xlabel('Размер списка', fontsize=12)
    plt.ylabel('Время выполнения (секунды)', fontsize=12)
    plt.title('Сравнение времени выполнения алгоритмов поиска', fontsize=14)
    plt.xscale('log')
    plt.yscale('log')
    plt.grid(True, which='both', linestyle='--', alpha=0.7)
    plt.legend(fontsize=12)
    plt.show()


    print("\nАНАЛИЗ ПРОИЗВОДИТЕЛЬНОСТИ:")
    print("Размер | Ускорение (раз)")
    print("------|----------------")
    for i, size in enumerate(sizes):
        speedup = linear_times[i] / binary_times[i] if binary_times[i] > 0 else 0
        print(f"{size:5d} | {speedup:12.1f} раз")

    print("\nВЫВОД: Бинарный поиск значительно эффективнее для больших списков!")


if __name__ == "__main__":
    compare_performance()