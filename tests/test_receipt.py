import pytest

from shop.receipt import total, preview


def test_total():
    assert total(1000, 200) == 1200


def test_negative():
    with pytest.raises(ValueError):
        total(-1, 0)


def test_exempt():
    assert preview(1000, 0) == "Total: 10.00"


def test_preview_includes_tax():
    assert preview(1000, 200) == "Total: 12.00"
