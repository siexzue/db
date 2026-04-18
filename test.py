from library_project import libraryDB

db = libraryDB('my_library.db')

try:
    db.cursor.execute('DELETE FROM books')
    db.conn.commit()
    print("🗑️ Старые данные удалены\n")
except Exception as e:
    print(f"Ошибка при очистке: {e}")

try:
    db.add_book("Война и мир", "Толстой", "Роман", 1869)
except Exception as e:
    print(f"Ошибка при добавлении 'Война и мир': {e}")

try:
    db.add_book("1984", "Оруэлл", "Антиутопия", 1949)
except Exception as e:
    print(f"Ошибка при добавлении '1984': {e}")

try:
    db.add_book("Мастер и Маргарита", "Булгаков", "Мистика", 1967)
except Exception as e:
    print(f"Ошибка при добавлении 'Мастер и Маргарита': {e}")

try:
    print("\n📚 Все книги:")
    for book in db.get_all_books():
        status = "✅" if book[4] == 1 else "📖"
        print(f"  {status} ID:{book[0]} - {book[1]} - {book[2]}")
except Exception as e:
    print(f"Ошибка при получении книг: {e}")

try:
    db.mark_as_read(1)
except Exception as e:
    print(f"Ошибка при отметке книги: {e}")

try:
    print("\n📖 Непрочитанные:")
    for book in db.get_unread_books():
        print(f"  ID:{book[0]} - {book[1]} - {book[2]}")
except Exception as e:
    print(f"Ошибка при получении непрочитанных: {e}")

try:
    stats = db.get_stats()
    print(f"\n📊 Статистика:")
    print(f"  Всего книг: {stats['total']}")
    print(f"  Прочитано: {stats['read']}")
    print(f"  Не прочитано: {stats['unread']}")
except Exception as e:
    print(f"Ошибка при получении статистики: {e}")

try:
    db.close()
except Exception as e:
    print(f"Ошибка при закрытии: {e}")