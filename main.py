import random
import time
from statistics import mean
import matplotlib.pyplot as plt


# Алгоритм 1: Merge Sort
def merge(left, right):
    """
    Сливает два уже отсортированных списка в один отсортированный список.
    left  - левый отсортированный список
    right - правый отсортированный список

    Возвращает новый отсортированный список.
    """
    result = []
    i = 0  # указатель на текущий элемент в left
    j = 0  # указатель на текущий элемент в right

    # Пока в обоих списках есть элементы, сравниваем их и
    # добавляем в результирующий список меньший из двух
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Если в левом списке остались элементы, добавляем их в конец
    while i < len(left):
        result.append(left[i])
        i += 1

    # Если в правом списке остались элементы, добавляем их в конец
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def merge_sort(arr):
    """
    Рекурсивная сортировка слиянием.
    На вход получает список arr.
    Возвращает новый отсортированный список.
    """
    # Базовый случай рекурсии:
    # если в списке 0 или 1 элемент, он уже отсортирован
    if len(arr) <= 1:
        return arr

    # Находим середину списка
    mid = len(arr) // 2

    # Рекурсивно сортируем левую и правую половины
    left_part = merge_sort(arr[:mid])
    right_part = merge_sort(arr[mid:])

    # Сливаем две отсортированные половины
    return merge(left_part, right_part)


# Алгоритм 2: Quick Sort
def quick_sort(arr):
    """
    Рекурсивная быстрая сортировка.
    В качестве опорного элемента берётся элемент из середины списка.
    Возвращает новый отсортированный список.
    """
    # Базовый случай:
    # список длины 0 или 1 уже отсортирован
    if len(arr) <= 1:
        return arr

    # Выбираем опорный элемент
    pivot = arr[len(arr) // 2]

    # Формируем три списка:
    # элементы меньше pivot,
    # элементы равные pivot,
    # элементы больше pivot
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]

    # Рекурсивно сортируем левую и правую части
    return quick_sort(less) + equal + quick_sort(greater)


# Генерация тестовых данных
def generate_random_array(n):
    """
    Генерирует массив из n случайных целых чисел.
    """
    return [random.randint(0, 10**6) for _ in range(n)]


def generate_sorted_array(n):
    """
    Генерирует уже отсортированный массив размера n.
    """
    return list(range(n))


def generate_reverse_array(n):
    """
    Генерирует массив размера n, отсортированный в обратном порядке.
    """
    return list(range(n, 0, -1))


def generate_nearly_sorted_array(n):
    """
    Генерирует почти отсортированный массив:
    сначала создаётся отсортированный массив,
    затем в нём выполняется небольшое число случайных перестановок.
    """
    arr = list(range(n))

    # Количество случайных обменов = примерно 1% от размера массива
    swaps = max(1, n // 100)

    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        arr[i], arr[j] = arr[j], arr[i]

    return arr


# Измерение времени
def measure_time(sort_function, arr, repeats=5):
    """
    Измеряет среднее время выполнения сортировки.

    sort_function - функция сортировки
    arr           - исходный массив
    repeats       - сколько раз повторять измерение

    Возвращает среднее время в секундах.
    """
    times = []

    for _ in range(repeats):
        # Копируем массив, чтобы каждый запуск работал с одинаковыми данными
        arr_copy = arr.copy()

        start = time.perf_counter()
        sorted_arr = sort_function(arr_copy)
        end = time.perf_counter()

        # Проверка корректности сортировки
        if sorted_arr != sorted(arr):
            raise ValueError(f"Ошибка: функция {sort_function.__name__} отсортировала массив неверно")

        times.append(end - start)

    return mean(times)


# Проведение полного эксперимента
def run_experiments():
    """
    Запускает серию тестов для обоих алгоритмов
    на разных размерах и типах входных данных.

    Возвращает словарь с результатами.
    """
    sizes = [1000, 5000, 10000, 50000]

    data_generators = {
        "Случайные": generate_random_array,
        "Почти отсортированные": generate_nearly_sorted_array,
        "Отсортированные": generate_sorted_array,
        "Обратные": generate_reverse_array
    }

    results = {}

    for data_type, generator in data_generators.items():
        results[data_type] = {}

        print(f"\n=== Тип данных: {data_type} ===")

        for size in sizes:
            arr = generator(size)

            merge_time = measure_time(merge_sort, arr, repeats=5)
            quick_time = measure_time(quick_sort, arr, repeats=5)

            results[data_type][size] = {
                "Merge Sort": merge_time,
                "Quick Sort": quick_time
            }

            print(
                f"Размер: {size:>6} | "
                f"Merge Sort: {merge_time:.6f} сек | "
                f"Quick Sort: {quick_time:.6f} сек"
            )

    return results


# Печать результатов в виде таблиц
def print_results_tables(results):
    """
    Красиво выводит результаты в консоль в табличной форме.
    """
    for data_type, size_data in results.items():
        print(f"\nТаблица результатов для типа данных: {data_type}")
        print("-" * 65)
        print(f"{'Размер массива':<20}{'Merge Sort (сек)':<20}{'Quick Sort (сек)':<20}")
        print("-" * 65)

        for size, times in size_data.items():
            print(f"{size:<20}{times['Merge Sort']:<20.6f}{times['Quick Sort']:<20.6f}")


# Построение графиков
def plot_results(results):
    """
    Строит отдельный график для каждого типа входных данных.
    На каждом графике отображаются две линии:
    Merge Sort и Quick Sort.
    """
    for data_type, size_data in results.items():
        sizes = list(size_data.keys())
        merge_times = [size_data[size]["Merge Sort"] for size in sizes]
        quick_times = [size_data[size]["Quick Sort"] for size in sizes]

        plt.figure(figsize=(8, 5))
        plt.plot(sizes, merge_times, marker='o', label='Merge Sort')
        plt.plot(sizes, quick_times, marker='s', label='Quick Sort')

        plt.title(f"Сравнение времени выполнения\nТип данных: {data_type}")
        plt.xlabel("Размер массива")
        plt.ylabel("Среднее время выполнения (сек)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()


# Основная точка входа
def main():
    """
    Главная функция программы:
    1. запускает эксперименты,
    2. выводит таблицы,
    3. строит графики.
    """
    results = run_experiments()
    print_results_tables(results)
    plot_results(results)


if __name__ == "__main__":
    main()
