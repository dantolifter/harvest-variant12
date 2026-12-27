def test_calc_displays_result(filled_tab):
    filled_tab.net_button.click()
    assert filled_tab.net_result.text() == '12.00'
    assert filled_tab.history.count() == 1
    assert 'Чистый доход на 1 га = 12.00' in filled_tab.history.item(0).text()
