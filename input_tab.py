import math
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QComboBox,
    QLineEdit, QPushButton, QLabel, QMessageBox, QListWidget,
)
from sqlalchemy.exc import SQLAlchemyError
from database import session, Record, CULTURES, PRICES, MARKETABILITY


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.culture = QComboBox()
        self.culture.addItems(CULTURES)
        self.year = QLineEdit()
        self.area = QLineEdit()
        self.yield_ = QLineEdit()
        self.production_cost = QLineEdit()
        self.cost = QLineEdit()
        self.labor = QLineEdit()

        form.addRow('Культура:', self.culture)
        form.addRow('Год:', self.year)
        form.addRow('Площадь, га:', self.area)
        form.addRow('Урожайность, ц/га:', self.yield_)
        form.addRow('Затраты на 1 ц, ден. ед.:', self.production_cost)
        form.addRow('Себестоимость 1 ц, ден. ед.:', self.cost)
        form.addRow('Оплата труда всего, ден. ед.:', self.labor)
        layout.addLayout(form)

        self.harvest_result = QLineEdit()
        self.sales_result = QLineEdit()
        self.net_result = QLineEdit()
        self.gross_result = QLineEdit()
        self.profit_result = QLineEdit()
        self.results = [
            self.harvest_result, self.sales_result, self.net_result,
            self.gross_result, self.profit_result,
        ]
        for field in self.results:
            field.setReadOnly(True)

        self.harvest_button = QPushButton('Валовой сбор, ц')
        self.sales_button = QPushButton('Количество реализации, ц')
        self.net_button = QPushButton('Чистый доход на 1 га')
        self.gross_button = QPushButton('Валовой доход на 1 га')
        self.profit_button = QPushButton('Уровень рентабельности, %')

        self.harvest_button.clicked.connect(self.calc_harvest)
        self.sales_button.clicked.connect(self.calc_sales)
        self.net_button.clicked.connect(self.calc_net)
        self.gross_button.clicked.connect(self.calc_gross)
        self.profit_button.clicked.connect(self.calc_profit)

        rows = [
            (self.harvest_button, self.harvest_result),
            (self.sales_button, self.sales_result),
            (self.net_button, self.net_result),
            (self.gross_button, self.gross_result),
            (self.profit_button, self.profit_result),
        ]
        for button, field in rows:
            row = QHBoxLayout()
            row.addWidget(button)
            row.addWidget(field)
            layout.addLayout(row)

        self.save_button = QPushButton('Сохранить в БД')
        self.save_button.clicked.connect(self.save)
        layout.addWidget(self.save_button)
        layout.addWidget(QLabel('История расчётов'))
        self.history = QListWidget()
        self.history.setMaximumHeight(120)
        layout.addWidget(self.history)
        layout.addStretch()

        fields = [
            self.year, self.area, self.yield_, self.production_cost,
            self.cost, self.labor,
        ]
        for field in fields:
            field.textChanged.connect(self.clear_results)
        self.culture.currentTextChanged.connect(self.clear_results)

    def clear_results(self):
        for field in self.results:
            field.clear()

    def calculate(self):
        try:
            self.year_value = int(self.year.text())
            self.area_value = float(self.area.text().replace(',', '.'))
            self.yield_value = float(self.yield_.text().replace(',', '.'))
            self.production_value = float(
                self.production_cost.text().replace(',', '.')
            )
            self.cost_value = float(self.cost.text().replace(',', '.'))
            self.labor_value = float(self.labor.text().replace(',', '.'))
        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля числами.')
            return False

        numbers = [
            self.area_value, self.yield_value, self.production_value,
            self.cost_value, self.labor_value,
        ]
        for number in numbers:
            if not math.isfinite(number) or number < 0:
                QMessageBox.warning(
                    self, 'Ошибка', 'Нужны конечные неотрицательные числа.'
                )
                return False
        if self.area_value == 0 or self.cost_value == 0:
            QMessageBox.warning(
                self, 'Ошибка', 'Площадь и себестоимость должны быть больше 0.'
            )
            return False
        if self.year_value < 1900 or self.year_value > 2100:
            QMessageBox.warning(self, 'Ошибка', 'Год должен быть от 1900 до 2100.')
            return False

        index = self.culture.currentIndex()
        self.price_value = PRICES[index]
        self.marketability_value = MARKETABILITY[index]
        self.harvest = self.area_value * self.yield_value
        self.sales = self.harvest * self.marketability_value
        self.net = (
            self.price_value * self.harvest - self.cost_value * self.harvest
        ) / self.area_value
        self.gross = (
            self.price_value * self.harvest
            - (self.production_value * self.harvest - self.labor_value)
        ) / self.area_value
        self.profit = (
            (self.price_value - self.cost_value) / self.cost_value * 100
        )
        for number in [self.harvest, self.sales, self.net, self.gross, self.profit]:
            if not math.isfinite(number):
                QMessageBox.warning(self, 'Ошибка', 'Слишком большие числа.')
                return False
        return True

    def add_history(self, title, value):
        text = f'{self.culture.currentText()}, {self.year_value}: '
        text = text + f'{title} = {value:.2f}'
        self.history.insertItem(0, text)
        if self.history.count() > 5:
            self.history.takeItem(5)

    def calc_harvest(self):
        if self.calculate():
            self.harvest_result.setText(f'{self.harvest:.2f}')
            self.add_history('Валовой сбор', self.harvest)

    def calc_sales(self):
        if self.calculate():
            self.sales_result.setText(f'{self.sales:.2f}')
            self.add_history('Количество реализации', self.sales)

    def calc_net(self):
        if self.calculate():
            self.net_result.setText(f'{self.net:.2f}')
            self.add_history('Чистый доход на 1 га', self.net)

    def calc_gross(self):
        if self.calculate():
            self.gross_result.setText(f'{self.gross:.2f}')
            self.add_history('Валовой доход на 1 га', self.gross)

    def calc_profit(self):
        if self.calculate():
            self.profit_result.setText(f'{self.profit:.2f}')
            self.add_history('Рентабельность', self.profit)

    def save(self):
        if not self.calculate():
            return
        record = Record(
            culture=self.culture.currentText(), year=self.year_value,
            area=self.area_value, yield_=self.yield_value,
            production_cost=self.production_value, cost=self.cost_value,
            labor=self.labor_value, price=self.price_value,
            marketability=self.marketability_value,
            gross_harvest=self.harvest, sales_quantity=self.sales,
            net_income=self.net, gross_income=self.gross,
            profitability=self.profit,
        )
        try:
            session.add(record)
            session.commit()
            QMessageBox.information(self, 'Готово', 'Запись сохранена.')
        except SQLAlchemyError:
            session.rollback()
            QMessageBox.warning(self, 'Ошибка БД', 'Не удалось сохранить запись.')
