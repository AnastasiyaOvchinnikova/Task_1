import pytest
from unittest.mock import Mock
from burger import Burger


class TestBurger:
    """
    Тесты для класса Burger (бургер).
    
    Класс Burger управляет:
    - булочкой (bun)
    - списком ингредиентов (ingredients)
    
    Методы:
    - set_buns() — установить булочку
    - add_ingredient() — добавить ингредиент
    - remove_ingredient() — удалить ингредиент по индексу
    - move_ingredient() — переместить ингредиент
    - get_price() — рассчитать цену бургера
    - get_receipt() — получить чек
    """

    def test_set_buns_stores_bun_correctly(self):
        """Проверка: метод set_buns() сохраняет булочку в бургере."""
        burger = Burger()
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_increases_ingredients_length_by_one(self):
        """Проверка: метод add_ingredient() увеличивает длину списка ингредиентов на 1."""
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1

    def test_add_ingredient_places_new_ingredient_at_end(self):
        """Проверка: новый ингредиент добавляется в конец списка."""
        burger = Burger()
        ing1 = Mock()
        ing2 = Mock()
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        assert burger.ingredients[-1] == ing2

    def test_remove_ingredient_decreases_length_by_one(self):
        """Проверка: метод remove_ingredient() уменьшает длину списка на 1."""
        burger = Burger()
        burger.add_ingredient(Mock())
        burger.add_ingredient(Mock())
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1

    def test_remove_ingredient_removes_element_at_index(self):
        """Проверка: метод remove_ingredient() удаляет элемент по указанному индексу."""
        burger = Burger()
        ing1 = Mock()
        ing2 = Mock()
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.remove_ingredient(0)
        assert burger.ingredients[0] == ing2

    @pytest.mark.parametrize("index, new_index", [
        (0, 1), (1, 0), (0, 2), (2, 0), (1, 1),
    ])
    def test_move_ingredient_moves_element_to_new_position(self, index, new_index):
        """
        Проверка: метод move_ingredient() перемещает элемент на новую позицию.
        Параметризация: разные комбинации индексов.
        """
        burger = Burger()
        ingredients = [Mock(), Mock(), Mock()]
        for ing in ingredients:
            burger.add_ingredient(ing)
        moved = burger.ingredients[index]
        burger.move_ingredient(index, new_index)
        assert burger.ingredients[new_index] == moved

    def test_get_price_returns_doubled_bun_price_plus_ingredients_sum(self):
        """
        Проверка: метод get_price() возвращает правильную цену бургера.
        Формула: цена булочки × 2 + сумма цен всех ингредиентов.
        """
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100
        mock_ing1 = Mock()
        mock_ing1.get_price.return_value = 50
        mock_ing2 = Mock()
        mock_ing2.get_price.return_value = 75
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ing1)
        burger.add_ingredient(mock_ing2)
        assert burger.get_price() == 325

    def test_get_receipt_includes_bun_name_at_top(self):
        """Проверка: чек содержит название булочки в верхней части."""
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100
        mock_ing = Mock()
        mock_ing.get_type.return_value = "SAUCE"
        mock_ing.get_name.return_value = "hot sauce"
        mock_ing.get_price.return_value = 50
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ing)
        receipt = burger.get_receipt()
        assert "(==== black bun ====)" in receipt

    def test_get_receipt_includes_ingredient_with_lowercase_type(self):
        """Проверка: тип ингредиента в чеке отображается в нижнем регистре."""
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100
        mock_ing = Mock()
        mock_ing.get_type.return_value = "SAUCE"
        mock_ing.get_name.return_value = "hot sauce"
        mock_ing.get_price.return_value = 50
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ing)
        receipt = burger.get_receipt()
        assert "= sauce hot sauce =" in receipt

    def test_get_receipt_includes_price_line(self):
        """Проверка: чек содержит строку с итоговой ценой."""
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100
        mock_ing = Mock()
        mock_ing.get_type.return_value = "SAUCE"
        mock_ing.get_name.return_value = "hot sauce"
        mock_ing.get_price.return_value = 50
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ing)
        receipt = burger.get_receipt()
        assert "Price: 250" in receipt