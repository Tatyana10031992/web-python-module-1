def optimized_bubble_sort(arr):
    n = len(arr)
    sorted_arr = arr.copy()

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True

        if not swapped:
            break

    return sorted_arr


def demonstrate_algorithm():
  
    print("\n" + "=" * 50)
    print("Демонстрация работы алгоритма:")
    example = [64, 34, 25, 12, 22, 11, 90]
    print(f"Пример: {example}")

    n = len(example)
    arr = example.copy()

    for i in range(n):
        swapped = False
        print(f"\nПроход {i + 1}:")
        print(f"  Текущий список: {arr}")

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                print(f"    Перестановка: {arr[j + 1]} и {arr[j]} -> {arr}")

        if not swapped:
            print("  Перестановок не было — список отсортирован!")
            break
        else:
            print(f"  После прохода: {arr}")

    print(f"Итоговый результат: {arr}")


def main():
    print("Программа: Усовершенствованная пузырьковая сортировка")
    print("=" * 50)

    while True:
        try:
            user_input = input("Введите числа через пробел: ")
            numbers = list(map(int, user_input.split()))
            if len(numbers) == 0:
                print("Ошибка: введите хотя бы одно число.")
                continue
            break
        except ValueError:
            print("Ошибка: пожалуйста, вводите только целые числа.")

    print(f"Исходный список: {numbers}")
    sorted_numbers = optimized_bubble_sort(numbers)
    print(f"Отсортированный список: {sorted_numbers}")


    demonstrate_algorithm()

if __name__ == "__main__":
    main()

    
    
    
