from database import Database
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:
    """
    Тесты для класса Database (база данных).
    
    Класс Database хранит:
    - список булочек (buns)
    - список ингредиентов (ingredients)
    
    Методы:
    - available_buns() — возвращает список всех булочек
    - available_ingredients() — возвращает список всех ингредиентов
    """

    def test_available_buns_returns_list_of_3_buns(self):
        """Проверка: метод available_buns() возвращает список из 3 булочек."""
        db = Database()
        assert len(db.available_buns()) == 3

    def test_available_buns_first_bun_has_name_black_bun(self):
        """Проверка: первая булочка имеет название 'black bun'."""
        db = Database()
        assert db.available_buns()[0].get_name() == "black bun"

    def test_available_buns_first_bun_has_price_100(self):
        """Проверка: первая булочка имеет цену 100."""
        db = Database()
        assert db.available_buns()[0].get_price() == 100

    def test_available_buns_second_bun_has_name_white_bun(self):
        """Проверка: вторая булочка имеет название 'white bun'."""
        db = Database()
        assert db.available_buns()[1].get_name() == "white bun"

    def test_available_buns_second_bun_has_price_200(self):
        """Проверка: вторая булочка имеет цену 200."""
        db = Database()
        assert db.available_buns()[1].get_price() == 200

    def test_available_buns_third_bun_has_name_red_bun(self):
        """Проверка: третья булочка имеет название 'red bun'."""
        db = Database()
        assert db.available_buns()[2].get_name() == "red bun"

    def test_available_buns_third_bun_has_price_300(self):
        """Проверка: третья булочка имеет цену 300."""
        db = Database()
        assert db.available_buns()[2].get_price() == 300

    def test_available_ingredients_returns_list_of_6_ingredients(self):
        """Проверка: метод available_ingredients() возвращает список из 6 ингредиентов."""
        db = Database()
        assert len(db.available_ingredients()) == 6

    def test_available_ingredients_first_has_type_SAUCE(self):
        """Проверка: первый ингредиент имеет тип SAUCE."""
        db = Database()
        assert db.available_ingredients()[0].get_type() == INGREDIENT_TYPE_SAUCE

    def test_available_ingredients_first_has_name_hot_sauce(self):
        """Проверка: первый ингредиент имеет название 'hot sauce'."""
        db = Database()
        assert db.available_ingredients()[0].get_name() == "hot sauce"

    def test_available_ingredients_first_has_price_100(self):
        """Проверка: первый ингредиент имеет цену 100."""
        db = Database()
        assert db.available_ingredients()[0].get_price() == 100

    def test_available_ingredients_second_has_type_SAUCE(self):
        """Проверка: второй ингредиент имеет тип SAUCE."""
        db = Database()
        assert db.available_ingredients()[1].get_type() == INGREDIENT_TYPE_SAUCE

    def test_available_ingredients_second_has_name_sour_cream(self):
        """Проверка: второй ингредиент имеет название 'sour cream'."""
        db = Database()
        assert db.available_ingredients()[1].get_name() == "sour cream"

    def test_available_ingredients_second_has_price_200(self):
        """Проверка: второй ингредиент имеет цену 200."""
        db = Database()
        assert db.available_ingredients()[1].get_price() == 200

    def test_available_ingredients_third_has_type_SAUCE(self):
        """Проверка: третий ингредиент имеет тип SAUCE."""
        db = Database()
        assert db.available_ingredients()[2].get_type() == INGREDIENT_TYPE_SAUCE

    def test_available_ingredients_third_has_name_chili_sauce(self):
        """Проверка: третий ингредиент имеет название 'chili sauce'."""
        db = Database()
        assert db.available_ingredients()[2].get_name() == "chili sauce"

    def test_available_ingredients_third_has_price_300(self):
        """Проверка: третий ингредиент имеет цену 300."""
        db = Database()
        assert db.available_ingredients()[2].get_price() == 300

    def test_available_ingredients_fourth_has_type_FILLING(self):
        """Проверка: четвёртый ингредиент имеет тип FILLING."""
        db = Database()
        assert db.available_ingredients()[3].get_type() == INGREDIENT_TYPE_FILLING

    def test_available_ingredients_fourth_has_name_cutlet(self):
        """Проверка: четвёртый ингредиент имеет название 'cutlet'."""
        db = Database()
        assert db.available_ingredients()[3].get_name() == "cutlet"

    def test_available_ingredients_fourth_has_price_100(self):
        """Проверка: четвёртый ингредиент имеет цену 100."""
        db = Database()
        assert db.available_ingredients()[3].get_price() == 100

    def test_available_ingredients_fifth_has_type_FILLING(self):
        """Проверка: пятый ингредиент имеет тип FILLING."""
        db = Database()
        assert db.available_ingredients()[4].get_type() == INGREDIENT_TYPE_FILLING

    def test_available_ingredients_fifth_has_name_dinosaur(self):
        """Проверка: пятый ингредиент имеет название 'dinosaur'."""
        db = Database()
        assert db.available_ingredients()[4].get_name() == "dinosaur"

    def test_available_ingredients_fifth_has_price_200(self):
        """Проверка: пятый ингредиент имеет цену 200."""
        db = Database()
        assert db.available_ingredients()[4].get_price() == 200

    def test_available_ingredients_sixth_has_type_FILLING(self):
        """Проверка: шестой ингредиент имеет тип FILLING."""
        db = Database()
        assert db.available_ingredients()[5].get_type() == INGREDIENT_TYPE_FILLING

    def test_available_ingredients_sixth_has_name_sausage(self):
        """Проверка: шестой ингредиент имеет название 'sausage'."""
        db = Database()
        assert db.available_ingredients()[5].get_name() == "sausage"

    def test_available_ingredients_sixth_has_price_300(self):
        """Проверка: шестой ингредиент имеет цену 300."""
        db = Database()
        assert db.available_ingredients()[5].get_price() == 300