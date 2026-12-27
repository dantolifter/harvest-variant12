import pytest
from PyQt5.QtWidgets import QMessageBox
from database import Record


def test_save_writes_record(monkeypatch, clean_db, filled_tab):
    def show_information(parent, title, text):
        pass

    monkeypatch.setattr(QMessageBox, 'information', show_information)
    filled_tab.save_button.click()
    records = clean_db.query(Record).all()
    assert len(records) == 1
    row = records[0]
    assert row.culture == 'Ячмень'
    assert row.year == 2026
    assert row.area == pytest.approx(100)
    assert row.yield_ == pytest.approx(30)
    assert row.production_cost == pytest.approx(0.6)
    assert row.cost == pytest.approx(0.8)
    assert row.labor == pytest.approx(100)
    assert row.price == pytest.approx(1.2)
    assert row.marketability == pytest.approx(0.8)
    assert row.gross_harvest == pytest.approx(3000)
    assert row.sales_quantity == pytest.approx(2400)
    assert row.net_income == pytest.approx(12)
    assert row.gross_income == pytest.approx(19)
    assert row.profitability == pytest.approx(50)
