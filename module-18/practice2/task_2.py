def sort_by_titles(titles, years):
    combined = sorted(zip(titles, years), key=lambda x: x[0].lower())
    sorted_titles, sorted_years = zip(*combined) if combined else ([], [])
    return list(sorted_titles), list(sorted_years)

def sort_by_years(titles, years):
    combined = sorted(zip(titles, years), key=lambda x: x[1])
    sorted_titles, sorted_years = zip(*combined) if combined else ([], [])
    return list(sorted_titles), list(sorted_years)

def print_books(titles, years):
    if not titles:
        print("Список книг пуст.")
        return

    print("Список книг:")
    print("-" * 50)
    for i, (title, year) in enumerate(zip(titles, years), 1):
        print(f"{i}. {title} ({year})")
    print("-" * 50)
    
def main():
    print("Программа «Книги»")
    print("=" * 50)
    
    book_titles = [
        "Война и мир",
        "Преступление и наказание",
        "Мастер и Маргарита"
    ]
    
    book_years = [1869, 1866, 1966]
    
    print(f"Начальное количество книг: {len(book_titles)}")

    while True:
        print("\n" + "=" * 50)
        print("МЕНЮ:")
        print("1 — Отсортировать по названию книг (по алфавиту)")
        print("2 — Отсортировать по годам выпуска (по возрастанию)")
        print("3 — Вывести список книг с названиями и годами выпуска")
        print("0 — Выход")
        print("=" * 50)
        
        choice = input("Выберите действие (0–3): ")

        if choice == '1':
            book_titles, book_years = sort_by_titles(book_titles, book_years)
            print("Список отсортирован по названиям книг (по алфавиту).")

        elif choice == '2':
            book_titles, book_years = sort_by_years(book_titles, book_years)
            print("Список отсортирован по годам выпуска (по возрастанию).")

        elif choice == '3':
            print_books(book_titles, book_years)

        elif choice == '0':
            print("До свидания!")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()

        


