# -*- coding: utf-8 -*-
import pytest
from books_collector import BooksCollector
from test_data import BooksCollectorData


class TestBooksCollector():
    #======= Фикстуры =======
    @pytest.fixture
    def books_collector(self):
        """Фикстура для создания объекта класса BooksCollector"""
        return BooksCollector()

    @pytest.fixture
    def test_data(self):
        """Фикстура для создания объекта класса BooksCollectorData"""
        return BooksCollectorData()
    
    @pytest.fixture
    def add_book_and_genre(self, books_collector, test_data):
        """Фикстура добавляет книгу и жанр из данных dataclass"""
        books_collector.add_new_book(test_data.book)
        books_collector.set_book_genre(test_data.book, test_data.genre)
    
    @pytest.fixture
    def add_book_in_favorites_list(self, add_book_and_genre,  books_collector, test_data):
        """Фикстура добавляет книгу в избранное"""
        books_collector.add_book_in_favorites(test_data.book)
    #======= Тесты =======
    def test_get_book_genre_returns_the_book(self,add_book_and_genre,books_collector, test_data):
        '''Тест проверяет функцию получение жанра книги по её имени'''
        assert books_collector.get_book_genre(test_data.book) == test_data.genre, f'Жанр {test_data.genre} не был получен'
    
    def test_add_new_book_add_book(self,books_collector, test_data):
        '''Тест добавляет книгу и проверяет, что книга была добалвена в качестве клча и жанр книги путсой'''
        books_collector.add_new_book(test_data.book)
        assert test_data.book in books_collector.get_books_genre(), f'Книга {test_data.book} не была добавленв'

    def test_add_new_book_does_not_add_book_duplicate(self,books_collector, test_data):
        '''Тест добавляет книги с одинаковым названием и проверяет, что дубликат не был добавлен'''
        books_collector.add_new_book(test_data.book)
        books_collector.add_new_book(test_data.book)
        assert len(books_collector.get_books_genre()) == 1, "Был добавлен дубликат книги"

    @pytest.mark.parametrize("book_name, book_genre", [
        ('Властелин Колец','Фантастика'),
        ('ОНО','Ужасы'),
        ('Шерлок Холмс','Детективы'),
        ('Незнайка','Мультфильмы'),
        ('Чемодан','Комедии')
    ], ids=['fantasy', 'horror', 'detective', 'cartoons', 'comedy'])
    def test_set_book_genre_set_valid_genre(self, books_collector, book_name, book_genre):
        '''Тест добавляет книгу и жанр книги и проверяет, что валидный жанр был добавлен'''
        books_collector.add_new_book(book_name)
        books_collector.set_book_genre(book_name, book_genre)
        assert books_collector.get_book_genre(book_name) == book_genre, f'Ожидали получить жанр {book_genre} для книги "{book_name}", но жанр пустой'

    @pytest.mark.parametrize("invalid_genre", [
        'Поэзия',
        'Роман',
        ''
    ], ids=['poetry', 'novel', 'none_string'])
    def test_set_book_genre_does_not_set_invalid_genre(self, books_collector, test_data, invalid_genre):
        '''Тест добавляет невалидный жанр, и проверяет, что жанр не установился'''
        books_collector.add_new_book(test_data.book)
        books_collector.set_book_genre(test_data.book, invalid_genre)
        assert books_collector.get_book_genre(test_data.book) == "", "Установился невалидный жанр"

    def test_get_books_with_specific_genre_returns_a_list_of_books_with_a_specific_genre(self, books_collector, test_data):
        '''Тест добавляет несколько книг, и проверяет, что вывелась книга нужного жанра'''
        books_collector.add_new_book(test_data.book)
        books_collector.add_new_book("Оно")
        books_collector.set_book_genre(test_data.book, test_data.genre)
        books_collector.set_book_genre("Оно", "Ужасы")
        assert books_collector.get_books_with_specific_genre(test_data.genre) == [test_data.book], 'Получена книга не того жанра'
    
    @pytest.mark.parametrize("invalid_genre", [
        'Поэзия',
        'Роман',
        ''
    ], ids=['poetry', 'novel', 'none_string'])
    def test_get_books_with_specific_genre_returns_empty_list_for_invalid_genre(self,books_collector, test_data, invalid_genre):
        '''Тест добавляет книгу и проверяет что выведится пустой список, если жанр невалидный или коллекция пуста'''
        books_collector.add_new_book(test_data.book)
        books_collector.set_book_genre(test_data.book, test_data.genre)
        assert books_collector.get_books_with_specific_genre(invalid_genre) == [], 'Была получена книга с невалидным жанром'
    
    def test_get_books_genre_reterns_books_dict(self,add_book_and_genre,books_collector, test_data):
        '''Тест добавляет книгу и жанр и проверяет, что вернулся словарь с книгой и жанром'''
        assert books_collector.get_books_genre() == {test_data.book:test_data.genre}, 'Вернулся неверный или пустой словарь'

    def test_get_books_for_children_returns_a_list_of_books_for_children(self,books_collector):
        '''Тест добавляет книги с жанрами и проверяет, что вернулся список книг, подходящих детям'''
        books_collector.add_new_book("Оно")
        books_collector.add_new_book("Шерлок")
        books_collector.add_new_book("Ведьмак")
        books_collector.set_book_genre("Оно", "Ужасы")
        books_collector.set_book_genre("Шерлок", "Детективы")
        books_collector.set_book_genre("Ведьмак", "Фантастика")
        assert books_collector.get_books_for_children() == ['Ведьмак'], 'Получена книга не того жанра'
    
    @pytest.mark.parametrize("genre", [
        'Фантастика',
        'Мультфильмы',
        'Комедии'
    ], ids=['fantasy', 'cartoons', 'comedy'])
    def test_get_books_for_children_suitable_children_genres(self,books_collector, test_data, genre):
        '''Тест добавляет книгу с детскими жанрами и проверяет, параметризацию по “детским” жанрам'''
        books_collector.add_new_book(test_data.book)
        books_collector.set_book_genre(test_data.book, genre)
        assert books_collector.get_books_for_children() == [test_data.book], 'Получен пустой список или книга не того жанра'
    
    def test_add_book_in_favorites_book_in_favorites(self, add_book_and_genre,books_collector, test_data):
        '''Тест добавляет книгу в избранное и проверяет, что она присутсвет в избранном'''
        books_collector.add_book_in_favorites(test_data.book)
        assert books_collector.get_list_of_favorites_books() == [test_data.book], f'Книга "{test_data.book}" не была добавлена в избранное'

    def test_add_book_in_favorites_book_in_favorites(self, add_book_and_genre,books_collector, test_data):
        '''Тест добавляет книгу в избранное и проверяет, что она присутсвет в избранном'''
        books_collector.add_book_in_favorites(test_data.book)
        assert books_collector.get_list_of_favorites_books() == [test_data.book], f'Книга "{test_data.book}" не была добавлена в избранное'

    def test_add_book_in_favorites_book_a_non_existent_book_was_not_added(self,books_collector, test_data):
        '''Тест проверяет, что несуществующая книга не была добавлена в список избранного'''
        books_collector.add_book_in_favorites(test_data.book)
        assert books_collector.get_list_of_favorites_books() == [], f' Ожидалось: отсутствие книги; Фактическое состояние: книга "{test_data.book}" найдена в избранном.'

    def test_delete_book_from_favorites_removes_book(self, add_book_in_favorites_list,books_collector, test_data):
        '''Тест проверяет, что книга удалена из избранного'''
        books_collector.delete_book_from_favorites(test_data.book)
        assert books_collector.get_list_of_favorites_books() == [], f'Книга "{test_data.book}" не была удалена из избранного'

    def test_get_list_of_favorites_books_returns_list_of_favorites_books(self, add_book_in_favorites_list, books_collector, test_data):
        assert books_collector.get_list_of_favorites_books() == [test_data.book], f'Ожидали список избранных с книгой "{test_data.book}"'
