import pytest
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:
    """
    Тесты для класса Ingredient (ингредиент: соус или начинка).
    
    Класс Ingredient хранит:
    - тип (type): SAUCE или FILLING
    - название (name)
    - цену (price)
    
    Методы:
    - get_type() — возвращает тип
    - get_name() — возвращает название
    - get_price() — возвращает цену
    """

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (INGREDIENT_TYPE_FILLING, "cutlet", 150),
        (INGREDIENT_TYPE_FILLING, "dinosaur", 250),
    ])
    def test_ingredient_get_type_returns_correct_type(self, ingredient_type, name, price):
        """
        Проверка: метод get_type() возвращает правильный тип ингредиента.
        """
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (INGREDIENT_TYPE_FILLING, "cutlet", 150),
        (INGREDIENT_TYPE_FILLING, "dinosaur", 250),
    ])
    def test_ingredient_get_name_returns_correct_name(self, ingredient_type, name, price):
        """
        Проверка: метод get_name() возвращает правильное название ингредиента.
        """
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (INGREDIENT_TYPE_FILLING, "cutlet", 150),
        (INGREDIENT_TYPE_FILLING, "dinosaur", 250),
    ])
    def test_ingredient_get_price_returns_correct_price(self, ingredient_type, name, price):
        """
        Проверка: метод get_price() возвращает правильную цену ингредиента.
        """
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price