import random
import timeit


def insertion_sort(arr):
    a = arr.copy()

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


def merge_sort(arr):
    if len(arr) <= 1:
        return arr.copy()

    middle = len(arr) // 2
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def generate_data(size, data_type):
    if data_type == "random":
        return [random.randint(0, size) for _ in range(size)]

    if data_type == "sorted":
        return list(range(size))

    if data_type == "reversed":
        return list(range(size, 0, -1))

    if data_type == "nearly_sorted":
        arr = list(range(size))

        for _ in range(max(1, size // 20)):
            i = random.randint(0, size - 1)
            j = random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]

        return arr

    raise ValueError("Unknown data type")


def benchmark(func, data, number=3):
    time = timeit.repeat(
        lambda: func(data),
        repeat=3,
        number=number
    )

    return min(time) / number


def main():
    random.seed(42)

    sizes = [1000, 5000, 10000]
    data_types = ["random", "sorted", "reversed", "nearly_sorted"]

    algorithms = [
        ("Insertion sort", insertion_sort),
        ("Merge sort", merge_sort),
        ("Timsort sorted()", sorted),
    ]

    print("| Size | Data type | Algorithm | Time, sec |")
    print("|---:|---|---|---:|")

    for size in sizes:
        for data_type in data_types:
            data = generate_data(size, data_type)

            for name, algorithm in algorithms:
                number = 1 if name == "Insertion sort" and size >= 5000 else 3
                result = benchmark(algorithm, data, number)

                print(f"| {size} | {data_type} | {name} | {result:.6f} |")


if __name__ == "__main__":
    main()