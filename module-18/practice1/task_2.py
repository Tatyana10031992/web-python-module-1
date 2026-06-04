def print_grades(grades):
    print("Оценки студента:", grades)

def retake_exam(grades):
    try:
        index = int(input("Введите номер оценки для пересдачи (1-10): ")) - 1
        if 0 <= index < len(grades):
            new_grade = int(input("Введите новую оценку (1-12): "))
            if 1 <= new_grade <= 12:
                grades[index] = new_grade
                print("Оценка успешно обновлена!")
            else:
                print("Ошибка: оценка должна быть от 1 до 12.")
        else:
            print("Ошибка: номер оценки должен быть от 1 до 10.")
    except ValueError:
        print("Ошибка: введите корректное число.")

def check_scholarship(grades):
    average = sum(grades) / len(grades)
    if average >= 10.7:
        print(f"Средний балл: {average:.2f}. Стипендия ВЫПЛАЧИВАЕТСЯ!")
    else:
        print(f"Средний балл: {average:.2f}. Стипендия не выплачивается.")

def sort_grades(grades):
    choice = input("Выберите порядок сортировки (1 — по возрастанию, 2 — по убыванию): ")
    if choice == '1':
        sorted_grades = sorted(grades)
        print("Отсортированные оценки (по возрастанию):", sorted_grades)
    elif choice == '2':
        sorted_grades = sorted(grades, reverse=True)
        print("Отсортированные оценки (по убыванию):", sorted_grades)
    else:
        print("Ошибка: выберите 1 или 2.")

def main():
    print("Программа «Успеваемость»")
    print("Введите 10 оценок студента (от 1 до 12):")

    grades = []
    for i in range(10):
        while True:
            try:
                grade = int(input(f"Оценка {i + 1}: "))
                if 1 <= grade <= 12:
                    grades.append(grade)
                    break
                else:
                    print("Ошибка: оценка должна быть от 1 до 12. Попробуйте снова.")
            except ValueError:
                print("Ошибка: введите целое число от 1 до 12.")

    while True:
        print("\n" + "=" * 40)
        print("МЕНЮ:")
        print("1 — Вывод оценок")
        print("2 — Пересдача экзамена")
        print("3 — Проверка стипендии")
        print("4 — Сортировка оценок")
        print("0 — Выход")
        print("=" * 40)

        choice = input("Выберите действие (0-4): ")

        if choice == '1':
            print_grades(grades)
        elif choice == '2':
            retake_exam(grades)
        elif choice == '3':
            check_scholarship(grades)
        elif choice == '4':
            sort_grades(grades)
        elif choice == '0':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()
