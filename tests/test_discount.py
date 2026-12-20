import pytest

from app.discount import final_price


@pytest.mark.parametrize(
    "amount, expected",
    [
        (1000, 1000),  # below threshold: no discount
        (4999, 4999),  # just below threshold: no discount
        (5000, 4750),  # threshold: 5 % discount
    ],
)
def test_final_price(amount, expected):
    assert final_price(amount) == expected


def test_zero_amount_raises():
    with pytest.raises(ValueError):
        final_price(0)


def test_negative_amount_raises():
    with pytest.raises(ValueError):
        final_price(-1)
