from main import BooksCollector
import pytest
# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2#Исправлено rating на genre

    @pytest.mark.parametrize('name', ['', 'А'*41])#1.1
    def test_add_new_book_rejects_empty_and_long_names(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()

    def test_add_new_book_duplicate_not_added(self):#1.2
        collector = BooksCollector()
        collector.add_new_book('Мы')
        collector.add_new_book('Мы')
        assert len(collector.get_books_genre()) == 1

    @pytest.mark.parametrize(
            'book_name, genre', 
            [
                ['Дюна','Фантастика'], 
                ['Оно', 'Ужасы'],
                ['Десять негритя', 'Детективы'],
                ['38 попугаев', 'Мультфильмы'],
                ['12 стульев', 'Комедии']
            ]
    )
    
    def test_set_book_genre_existing_name_and_genre_success(self, book_name, genre):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == genre

    def test_set_book_genre_invalid_genre_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Несуществующий жанр')
        assert collector.get_book_genre('Дюна') == ''

    def test_get_books_with_specific_genre_(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        result = collector.get_books_with_specific_genre('Фантастика')
        assert result == ['Дюна']

    def test_get_books_genre_return_empty_dict_when_no_books(self):
        collector = BooksCollector()
        assert collector.get_books_genre() == {}

    def test_get_books_genre_includes_book_after_addition(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        assert collector.get_books_genre() == {'Дюна': ''}

    def test_get_books_genre_return_correct_dict(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_books_genre() == {'Дюна': 'Фантастика'}

    def test_get_books_for_children_return_correct_childrens_books(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')

        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')

        collector.add_new_book('38 попугаев')
        collector.set_book_genre('38 попугаев', 'Мультфильмы')

        books_for_children = collector.get_books_for_children()
        
        assert 'Дюна' in books_for_children
        assert '38 попугаев' in books_for_children
        assert 'Оно' not in books_for_children

    def test_add_book_in_favorites_adds_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert 'Дюна' in collector.favorites

    def test_add_book_in_favorites_books_when_book_not_exists_return_empty_list(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Какая-то книга')
        assert collector.favorites == []

    def test_delete_book_from_favorites_book_is_removed_when_present(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')
        assert 'Дюна' not in collector.favorites

    def test_delete_book_from_favorites_does_nothing_if_book_not_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.delete_book_from_favorites('Оно')
        assert collector.favorites == []

    def test_get_list_of_favorites_books_returns_favorites_list(self):
        collector = BooksCollector()
        collector.favorites = ['Дюна', 'Оно']
        favorites = collector.get_list_of_favorites_books()
        assert favorites is collector.favorites
        assert favorites == ['Дюна', 'Оно']
