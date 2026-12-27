import os
import sys
import pytest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from PyQt5.QtWidgets import QApplication


@pytest.fixture(scope='session', autouse=True)
def qapp():
    return QApplication.instance() or QApplication([])


@pytest.fixture(autouse=True)
def clean_db(monkeypatch, tmp_path):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    import database
    import input_tab
    import chart_tab

    engine = create_engine(f'sqlite:///{tmp_path / "test.db"}')
    database.Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine)()
    for module in (database, input_tab, chart_tab):
        monkeypatch.setattr(module, 'session', test_session)
    yield test_session
    test_session.close()
    engine.dispose()


@pytest.fixture
def filled_tab(qapp):
    from input_tab import InputTab

    tab = InputTab()
    tab.culture.setCurrentText('Ячмень')
    tab.year.setText('2026')
    tab.area.setText('100')
    tab.yield_.setText('30')
    tab.production_cost.setText('0.6')
    tab.cost.setText('0.8')
    tab.labor.setText('100')
    yield tab
    tab.close()
