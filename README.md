# Финальный проект 4 спринта

## Описание
В данном проекте находятся задания для финального проекта 4 спринта яндекс практикума.

## Атоматизированные тесты `test_books_collector.py`
Данный репозиторий содержит набор автотестов для класса `BooksCollector`, реализованных с использованием `pytest`.
Тесты проверяют корректность работы с книгами, жанрами и списком избранного.

## Описание реализованных тестов

### 1. Добавление книг

* **`test_add_new_book_add_book`**
  Проверяет, что новая книга добавляется в коллекцию, а её жанр изначально пустой.

* **`test_add_new_book_does_not_add_book_duplicate`**
  Проверяет, что книга с одинаковым названием не может быть добавлена дважды.

---

### 2. Работа с жанрами книг

* **`test_get_book_genre_returns_the_book`**
  Проверяет корректное получение жанра книги по её названию.

* **`test_set_book_genre_set_valid_genre`**
  Проверяет установку валидных жанров для книг (с параметризацией).

* **`test_set_book_genre_does_not_set_invalid_genre`**
  Проверяет, что невалидные жанры не устанавливаются.

* **`test_get_books_with_specific_genre_returns_a_list_of_books_with_a_specific_genre`**
  Проверяет получение списка книг с конкретным жанром.

* **`test_get_books_with_specific_genre_returns_empty_list_for_invalid_genre`**
  Проверяет, что для невалидного жанра возвращается пустой список.

* **`test_get_books_genre_reterns_books_dict`**
  Проверяет, что метод возвращает корректный словарь книг и их жанров.

---

### 3. Книги для детей

* **`test_get_books_for_children_returns_a_list_of_books_for_children`**
  Проверяет, что возвращаются только книги с жанрами, допустимыми для детей.

* **`test_get_books_for_children_suitable_children_genres`**
  Проверяет корректную работу метода для разных «детских» жанров (параметризация).

---

### 4. Работа с избранным

* **`test_add_book_in_favorites_book_in_favorites`**
  Проверяет добавление существующей книги в список избранного.

* **`test_add_book_in_favorites_book_a_non_existent_book_was_not_added`**
  Проверяет, что несуществующая книга не может быть добавлена в избранное.

* **`test_delete_book_from_favorites_removes_book`**
  Проверяет удаление книги из списка избранного.



