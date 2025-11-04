from unittest.mock import Mock

import pytest

from practicum.burger import Burger
from practicum.ingredient_types import *


@pytest.fixture
def burger():
    """Создаёт пустой объект Burger для тестов."""
    return Burger()

@pytest.fixture()
def mock_bun():
    """Возвращает мок булки с именем 'black bun' и ценой 100."""
    mock_bun = Mock()
    mock_bun.get_name.return_value = "black bun"
    mock_bun.get_price.return_value = 100
    return mock_bun

@pytest.fixture()
def mock_filling():
    """
    Возвращает мок начинки с типом FILLING,
    именем 'cutlet' и ценой 150.
    """
    mock_filling = Mock()
    mock_filling.get_type.return_value = INGREDIENT_TYPE_FILLING
    mock_filling.get_name.return_value = "cutlet"
    mock_filling.get_price.return_value = 150
    return mock_filling

@pytest.fixture()
def mock_sauce():
    """
    Возвращает мок соуса с типом SAUCE,
    именем 'hot sauce' и ценой 50.
    """
    mock_sauce = Mock()
    mock_sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
    mock_sauce.get_name.return_value = "hot sauce"
    mock_sauce.get_price.return_value = 50
    return mock_sauce
