"""Receipt totals in integer cents."""


def total(subtotal, tax):
    if subtotal < 0:
        raise ValueError("Negative subtotal")
    return subtotal + tax


def preview(subtotal, tax):
    amount = subtotal
    return f"Total: {amount / 100:.2f}"
