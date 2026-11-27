import pytest
from cart import cart_total


def test_cart_total_simple():
    assert cart_total([120, 80, 50]) == 250


def test_cart_total_empty():
    assert cart_total([]) == 0


def test_cart_total_with_discount():
    assert cart_total([200, 100], discount=15) == 255.0


def test_cart_total_full_discount():
    assert cart_total([150, 90], discount=100) == 0.0


def test_cart_total_negative_price():
    with pytest.raises(ValueError):
        cart_total([100, -25])


def test_cart_total_invalid_discount():
    with pytest.raises(ValueError):
        cart_total([100, 50], discount=120)
