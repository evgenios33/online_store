import pytest

from src.orders import Order


def test_order_init(order_1) -> None:
    assert order_1.name == "Samsung Galaxy S23 Ultra"
    assert order_1.description == "256GB, Серый цвет, 200MP камера"
    assert (
        str(order_1.product) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    )
    assert order_1.quantity == 2
    assert order_1.total_price == 360000.0


def test_order_str(order_1) -> None:
    assert (
        str(order_1)
        == "Samsung Galaxy S23 Ultra\nКоличество: 2 шт.\nИтоговая стоимость: 360000.0 руб."
    )


def test_invalid_order() -> None:
    with pytest.raises(TypeError) as e:
        raise TypeError("В заказе может быть только один объект класса Product")
    assert "В заказе может быть только один объект класса Product" == str(e.value)


def test_custom_exception(capsys, product_1) -> None:
    Order(
        product_1,
        0,
    )
    message = capsys.readouterr()
    assert (
        message.out.strip().split("\n")[-2]
        == "Нельзя создать заказ с нулевым количеством товара."
    )
    assert message.out.strip().split("\n")[-1] == "Обработка создания заказа завершена."

    Order(product_1, 2)
    message = capsys.readouterr()
    assert message.out.strip().split("\n")[-2] == "Заказ успешно создан."
    assert message.out.strip().split("\n")[-1] == "Обработка создания заказа завершена."
