import pytest
from store import Store


def test_get_phone_price():

    # Arrange
    store = Store()

    # Act
    result = store.get_product_price("phone")

    # Assert
    assert result == 1000
    # EP


def test_get_invalid_product():

    # Arrange
    store = Store()

    # Act + Assert
    with pytest.raises(ValueError):
        store.get_product_price("camera")
    # EP


def test_negative_amount():

    # Arrange
    store = Store()

    # Act + Assert
    with pytest.raises(ValueError):
        store.calculate_discount(-1, "standard")
    # BVA


def test_zero_amount():

    # Arrange
    store = Store()

    # Act
    result = store.calculate_discount(0, "standard")

    # Assert
    assert result == 0
    # BVA


def test_standard_discount():

    # Arrange
    store = Store()

    # Act
    result = store.calculate_discount(1000, "standard")

    # Assert
    assert result == 50
    # EP


def test_premium_discount():

    # Arrange
    store = Store()

    # Act
    result = store.calculate_discount(1000, "premium")

    # Assert
    assert result == 100
    # EP


def test_vip_discount():

    # Arrange
    store = Store()

    # Act
    result = store.calculate_discount(1000, "vip")

    # Assert
    assert result == 150
    # EP


def test_invalid_customer_type():

    # Arrange
    store = Store()

    # Act + Assert
    with pytest.raises(ValueError):
        store.calculate_discount(1000, "gold")
    # EP


def test_empty_cart():

    # Arrange
    store = Store()

    # Act + Assert
    with pytest.raises(ValueError):
        store.calculate_total([])
    # BVA


def test_single_product_cart():

    # Arrange
    store = Store()

    # Act
    result = store.calculate_total(["phone"])

    # Assert
    assert result == 1000
    # EP


def test_multiple_products_cart():

    # Arrange
    store = Store()

    # Act
    result = store.calculate_total(["phone", "tablet"])

    # Assert
    assert result == 1500
    # EP


def test_invalid_product_cart():

    # Arrange
    store = Store()

    # Act + Assert
    with pytest.raises(ValueError):
        store.calculate_total(["camera"])
    # EP