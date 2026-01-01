from dataclasses import dataclass

@dataclass
class BooksCollectorData:
    """Создаем датакласс c данными"""
    book: str = 'Ведьмак'
    genre: str = 'Фантастика'
