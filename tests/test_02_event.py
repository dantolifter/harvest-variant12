from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab


def test_invalid_input_button_click(monkeypatch):
    warnings = []

    def show_warning(parent, title, text):
        warnings.append(text)

    monkeypatch.setattr(QMessageBox, 'warning', show_warning)
    tab = InputTab()
    tab.harvest_button.click()
    assert len(warnings) == 1
    assert tab.harvest_result.text() == ''
    tab.close()
