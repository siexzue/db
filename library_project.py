import sqlite3
from datetime import datetime

class libraryDB:
    def __init__(self, db_name='library.db'):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):  
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                genre TEXT NOT NULL,
                year INTEGER,
                is_read BOOLEAN DEFAULT 0,
                created_at DATE DEFAULT CURRENT_DATE                        
            )
        """)
        self.conn.commit()
        print("Таблица создана!")

    def add_book(self, title, author, genre, year=None):
        self.cursor.execute("""
            INSERT INTO books (title, author, genre, year)
            VALUES (?, ?, ?, ?)
        """, (title, author, genre, year))
        self.conn.commit()
        print(f"Книга {title} добавлена в библиотеку!")

    def get_all_books(self):
        self.cursor.execute("""
            SELECT id, title, author, genre, year, is_read, created_at
            FROM books
        """)
        return self.cursor.fetchall()
    
    def get_unread_books(self):
        self.cursor.execute("""
            SELECT id, title, author, genre, year, created_at
            FROM books
            WHERE is_read = 0
        """)
        return self.cursor.fetchall()
    
    def mark_as_read(self, book_id):
        self.cursor.execute('UPDATE books SET is_read = 1 WHERE id = ?', (book_id,))
        self.conn.commit()
        print(f"Книга {book_id} отмечена как прочитанная!")
        
    def delete_book(self, book_id):
        self.cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
        self.conn.commit()
        print(f"Книга {book_id} удалена!")

    def search_by_author(self, author):
        self.cursor.execute('SELECT title, year FROM books WHERE author LIKE ?', (f'%{author}%',))
        return self.cursor.fetchall()
    
    def get_stats(self):
        self.cursor.execute('SELECT COUNT(*) FROM books')
        total = self.cursor.fetchone()[0]

        self.cursor.execute('SELECT COUNT(*) FROM books WHERE is_read = 1')
        read = self.cursor.fetchone()[0]

        self.cursor.execute('SELECT AVG(year) FROM books WHERE year IS NOT NULL')
        avg_year_result = self.cursor.fetchone()[0]
        avg_year = avg_year_result if avg_year_result else 0
        
        return {
            'total': total,
            'read': read,
            'unread': total - read,
            'avg_year': round(avg_year, 2)
        }

    def search_by_genre(self, genre):
        self.cursor.execute('SELECT title, author, year FROM books WHERE genre LIKE ?', (f'%{genre}%',))
        return self.cursor.fetchall()
    
    def close(self):
        self.conn.close()
        print("Соединение закрыто!")


def main():
    db = libraryDB()

    while True:
        print("\n" + "="*40)
        print("📚 БИБЛИОТЕКА")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать непрочитанные")
        print("4. Отметить книгу как прочитанную")
        print("5. Удалить книгу")
        print("6. Поиск по автору")
        print("7. Статистика")
        print("8. Поиск по жанру")
        print("9. Выход")

        choice = input("\nВыбери действие (1-9): ")

        if choice == '1':
            title = input("Введите название книги: ")
            author = input("Введите автора: ")
            genre = input("Введите жанр: ")
            year_input = input("Введите год издания (или оставьте пустым): ")
            year = int(year_input) if year_input else None
            db.add_book(title, author, genre, year)

        elif choice == '2':
            books = db.get_all_books()
            if not books:
                print("📭 В библиотеке нет книг")
            else:
                for book in books:
                    print(f"\nID: {book[0]}")
                    print(f"Название: {book[1]}")
                    print(f"Автор: {book[2]}")
                    print(f"Жанр: {book[3]}")
                    print(f"Год издания: {book[4]}")
                    print(f"Прочитано: {'✅ Да' if book[5] == 1 else '📖 Нет'}")
                    print(f"Дата добавления: {book[6]}")
                    print("-"*40)

        elif choice == '3':
            books = db.get_unread_books()
            if not books:
                print("📭 Все книги прочитаны!")
            else:
                for book in books:
                    print(f"\nID: {book[0]}")
                    print(f"Название: {book[1]}")
                    print(f"Автор: {book[2]}")
                    print(f"Жанр: {book[3]}")
                    print(f"Год издания: {book[4]}")
                    print(f"Дата добавления: {book[5]}")
                    print("-"*40)

        elif choice == '4':
            try:
                book_id = int(input("Введите ID книги: "))
                db.mark_as_read(book_id)
            except ValueError:
                print("❌ Ошибка: ID должен быть числом")

        elif choice == '5':
            try:
                book_id = int(input("Введите ID книги: "))
                db.delete_book(book_id)
            except ValueError:
                print("❌ Ошибка: ID должен быть числом")

        elif choice == '6':
            author = input("Введите автора: ")
            books = db.search_by_author(author)
            if not books:
                print("Книги автора не найдены")
             
        elif choice == '7':
            stats = db.get_stats()
            print("\n📊 СТАТИСТИКА")
            print(f"  Всего книг: {stats['total']}")
            print(f"  Прочитано: {stats['read']}")
            print(f"  Не прочитано: {stats['unread']}")
            print(f"  Средний год издания: {stats['avg_year']}")

        elif choice == '8':
            genre = input("Введите жанр: ")
            books = db.search_by_genre(genre)
            if not books:
                print(f"📭 Книги жанра '{genre}' не найдены")
            else:
                print(f"\n📚 Книги жанра '{genre}':")
                for title, author, year in books:
                    print(f"  - {title} - {author} ({year})")

        elif choice == '9':
            db.close()
            print("👋 До свидания!")
            break

        else:
            print("❌ Неверный выбор! Введите число от 1 до 8")

if __name__ == '__main__':
    main()