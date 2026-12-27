import pytest


def test_formulas(filled_tab):
    assert filled_tab.calculate() is True
    assert filled_tab.harvest == pytest.approx(3000)
    assert filled_tab.sales == pytest.approx(2400)
    assert filled_tab.net == pytest.approx(12)
    assert filled_tab.gross == pytest.approx(19)
    assert filled_tab.profit == pytest.approx(50)
