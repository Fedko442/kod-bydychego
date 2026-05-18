import json
import os

FILE_NAME = "books.json"


def load_books():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_books(books):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)


def add_book(books):
    author = input("Введите автора книги: ")
    title = input("Введите название книги: ")

    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            print("Такая книга уже есть в списке!")
            return

    while True:
        try:
            rating = int(input("Введите оценку от 1 до 5: "))
            if 1 <= rating <= 5:
                break
            else:
                print("Оценка должна быть от 1 до 5.")
        except ValueError:
            print("Введите целое число.")

    date = input("Введите дату прочтения: ")

    book = {
        "author": author,
        "title": title,
        "rating": rating,
        "date": date
    }

    books.append(book)
    save_books(books)
    print("Книга добавлена!")


def show_books(books):
    if not books:
        print("Список книг пуст.")
        return

    print("\nСписок прочитанных книг:")
    for index, book in enumerate(books, start=1):
        print(
            f"{index}. Автор: {book['author']}, "
            f"Название: {book['title']}, "
            f"Оценка: {book['rating']}, "
            f"Дата: {book['date']}"
        )


def show_average_rating(books):
    if not books:
        print("Пока нет книг для расчёта средней оценки.")
        return

    total = sum(book["rating"] for book in books)
    average = total / len(books)

    print(f"Средняя оценка прочитанных книг: {average:.2f}")


def show_author_stats(books):
    if not books:
        print("Список книг пуст.")
        return

    stats = {}

    for book in books:
        author = book["author"]
        stats[author] = stats.get(author, 0) + 1

    print("\nСтатистика по авторам:")
    for author, count in stats.items():
        print(f"{author}: {count} книг(и)")


def delete_book(books):
    if not books:
        print("Удалять нечего. Список пуст.")
        return

    show_books(books)

    try:
        number = int(input("Введите номер книги для удаления: "))

        if 1 <= number <= len(books):
            deleted_book = books.pop(number - 1)
            save_books(books)
            print(f"Книга '{deleted_book['title']}' удалена.")
        else:
            print("Такого номера нет.")
    except ValueError:
        print("Введите число.")


def main():
    books = load_books()

    while True:
        print("\nМеню:")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_books(books)
        elif choice == "3":
            show_average_rating(books)
        elif choice == "4":
            show_author_stats(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            print("Выход из программы.")
            break
        else:
            print("Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()