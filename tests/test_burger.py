import pytest


class TestBurger:

    def test_set_buns(self, burger, mock_bun):
        """Проверка установки булочки в бургер."""
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @pytest.mark.parametrize(
        "ingredient_fixture",
        ["mock_filling", "mock_sauce"]
    )
    def test_add_ingredient(self, burger, request, ingredient_fixture):
        """Добавление ингредиента в бургер."""
        ingredient = request.getfixturevalue(ingredient_fixture)
        burger.add_ingredient(ingredient)
        assert burger.ingredients == [ingredient]

    @pytest.mark.parametrize(
        "ingredient_fixture",
        ["mock_filling", "mock_sauce"]
    )
    def test_remove_ingredient(self, burger, request, ingredient_fixture):
        """Удаление ингредиента из бургера."""
        ingredient = request.getfixturevalue(ingredient_fixture)
        burger.add_ingredient(ingredient)
        burger.remove_ingredient(0)
        assert burger.ingredients == []

    def test_move_ingredient(self, burger, mock_filling, mock_sauce):
        """Перемещение ингредиентов внутри бургера."""
        burger.add_ingredient(mock_filling)  # индекс 0
        burger.add_ingredient(mock_sauce)  # индекс 1

        # Перемещаем первый ингредиент на вторую позицию
        burger.move_ingredient(0, 1)

        # Проверяем порядок
        assert burger.ingredients[0] == mock_sauce
        assert burger.ingredients[1] == mock_filling

    def test_get_price(self, burger, mock_bun, mock_filling, mock_sauce):
        """Проверка расчёта цены бургера."""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(mock_sauce)

        # Расчёт цены вручную
        expected_price = (
                mock_bun.get_price() * 2
                + mock_sauce.get_price()
                + mock_filling.get_price()
        )

        assert burger.get_price() == expected_price

    def test_get_receipt(self, burger, mock_bun, mock_filling, mock_sauce):
        """Проверка формирования чека бургера."""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(mock_sauce)

        total_price = (
                mock_bun.get_price() * 2
                + mock_filling.get_price()
                + mock_sauce.get_price()
        )

        expected_receipt_content = [
            f"(==== {mock_bun.get_name()} ====)",
            f"= {mock_filling.get_type().lower()} {mock_filling.get_name()} =",
            f"= {mock_sauce.get_type().lower()} {mock_sauce.get_name()} =",
            f"(==== {mock_bun.get_name()} ====)\n",
            f"Price: {total_price}",
        ]
        expected_receipt = "\n".join(expected_receipt_content)

        assert burger.get_receipt() == expected_receipt
