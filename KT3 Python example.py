# Подключаем модуль для работы с CSV-файлами (таблицами вроде Excel)
import csv

# Функция: читает файл с книгами и возвращает все строки из него
def get_books(filename):
    # Открываем файл с указанным именем. Кодировка 'cp1251' нужна, потому что файл может содержать русские буквы.
    with open(filename, 'r', encoding='cp1251') as file:
        # Создаём "читалку" для CSV-файла. В этом файле колонки разделены символом "|"
        reader = csv.reader(file, delimiter='|')
        
        # Превращаем всё содержимое файла в список строк.
        # При этом убираем пустые строки или строки, где вообще ничего нет.
        rows = list(filter(lambda row: row and any(row), reader))
        
        # Возвращаем полученный список строк
        return rows


# Функция: оставляет только те книги, в названии которых есть определённое слово (например, "python")
def filtered_books(books, substring):
    # Первая строка — это заголовки колонок (например: isbn, title, price и т.д.)
    header = books[0]
    
    # Находим номер колонки с названием книги ("title")
    title_index = header.index('title')
    
    # Все остальные строки — это данные о книгах (без заголовка)
    data_rows = books[1:]
    
    # Оставляем только те строки, где:
    # - в строке достаточно данных (чтобы не выйти за пределы списка),
    # - и в названии книги (в колонке "title") есть наше искомое слово (substring).
    # Поиск делается без учёта регистра: и "Python", и "python" подойдут.
    filtered_data = filter(
        lambda row: len(row) > title_index and substring.lower() in row[title_index].lower(),
        data_rows
    )
    
    # Возвращаем результат: сначала заголовок, потом отфильтрованные строки
    return [header] + list(filtered_data)


# Функция: считает общую стоимость каждой книги (количество × цена) и возвращает пары (ISBN, общая_стоимость)
def transform_books(books):
    # Берём заголовки
    header = books[0]
    
    # Находим номера нужных колонок
    isbn_index = header.index('isbn')       # Номер колонки с ISBN (уникальный номер книги)
    quantity_index = header.index('quantity')  # Номер колонки с количеством экземпляров
    price_index = header.index('price')     # Номер колонки с ценой одной книги
    
    # Все строки с данными (без заголовка)
    data_rows = books[1:]
    
    # Для каждой строки создаём пару: (ISBN, количество × цена)
    # Например: ("123456789", 10 * 500.0) → ("123456789", 5000.0)
    transformed = map(
        lambda row: (
            row[isbn_index],                          # ISBN книги
            float(row[quantity_index]) * float(row[price_index])  # Общая стоимость
        ),
        data_rows
    )
    
    # Возвращаем список таких пар
    return list(transformed)


# --- Основная программа ---

# Шаг 1: Читаем все книги из файла "books.csv"
books = get_books("books.csv")

# Печатаем первые две строки (заголовок + первая книга), чтобы посмотреть, что прочитали
print("Задание 1 (первые 2 строки):", books[:2])

# Шаг 2: Оставляем только книги, в названии которых есть слово "python"
python_books = filtered_books(books, "python")

# Печатаем отфильтрованный список
print("\nЗадание 2 (отфильтровано):", python_books)

# Шаг 3: Считаем общую стоимость оставшихся книг (количество × цена) и получаем список пар (ISBN, сумма)
result = transform_books(python_books)

# Печатаем результат
print("\nЗадание 3 (результат):", result)