import pytest
from bun import Bun


class TestBun:
    """
    Тесты для класса Bun (булочка).
    
    Класс Bun хранит:
    - название (name)
    - цену (price)
    
    Методы:
    - get_name() — возвращает название
    - get_price() — возвращает цену
    """

    @pytest.mark.parametrize("name, price", [
        ("black bun", 100),
        ("white bun", 150),
        ("sesame bun", 200),
    ])
    def test_bun_get_name_returns_correct_name(self, name, price):
        """
        Проверка: метод get_name() возвращает правильное название булочки.
        """
        bun = Bun(name, price)
        assert bun.get_name() == name

    @pytest.mark.parametrize("name, price", [
        ("black bun", 100),
        ("white bun", 150),
        ("sesame bun", 200),
    ])
    def test_bun_get_price_returns_correct_price(self, name, price):
        """
        Проверка: метод get_price() возвращает правильную цену булочки.
        """
        bun = Bun(name, price)
        assert bun.get_price() == price