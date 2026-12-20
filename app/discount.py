import os
def final_price(amount: int) -> int:
    """Return the order amount with a 5 % discount applied when amount >= 5000.

    The result is rounded down to a whole ruble.
    Raises ValueError if amount is zero or negative.
    """
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount >= 5000:
        return amount * 95 // 100
    return amount

