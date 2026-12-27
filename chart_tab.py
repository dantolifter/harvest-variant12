from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton, QLabel,
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record, CULTURES


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        filters = QHBoxLayout()
        self.f_culture = QComboBox()
        self.f_culture.addItem('Все')
        self.f_culture.addItems(CULTURES)
        self.f_year = QComboBox()
        self.reload_years()
        self.button = QPushButton('График')
        self.button.clicked.connect(self.draw)
        filters.addWidget(QLabel('Культура:'))
        filters.addWidget(self.f_culture)
        filters.addWidget(QLabel('Год:'))
        filters.addWidget(self.f_year)
        filters.addWidget(self.button)
        layout.addLayout(filters)

        self.figure = Figure(figsize=(8, 5), tight_layout=True)
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        self.bars = []
        self.titles = []
        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)
        self.canvas.mpl_connect('figure_leave_event', self.on_move)

    def reload_years(self):
        selected = self.f_year.currentText()
        self.f_year.clear()
        self.f_year.addItem('Все')
        records = session.query(Record).order_by(Record.year).all()
        for record in records:
            year = str(record.year)
            if self.f_year.findText(year) == -1:
                self.f_year.addItem(year)
        if self.f_year.findText(selected) != -1:
            self.f_year.setCurrentText(selected)

    def draw(self):
        self.reload_years()
        query = session.query(Record)
        if self.f_culture.currentText() != 'Все':
            query = query.filter(Record.culture == self.f_culture.currentText())
        if self.f_year.currentText() != 'Все':
            query = query.filter(Record.year == int(self.f_year.currentText()))
        records = query.order_by(Record.year, Record.culture, Record.id).all()

        self.figure.clear()
        self.bars = []
        self.titles = []
        self.canvas.setCursor(Qt.ArrowCursor)
        ax = self.figure.add_subplot(111)
        if len(records) == 0:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
            ax.set_axis_off()
        else:
            positions = []
            labels = []
            position = 0
            for record in records:
                net_bar = ax.barh(
                    position, record.net_income, height=0.35, color='steelblue'
                )[0]
                gross_bar = ax.barh(
                    position + 0.4, record.gross_income,
                    height=0.35, color='seagreen'
                )[0]
                self.bars.append(net_bar)
                self.bars.append(gross_bar)
                title = f'{record.culture}, {record.year}, №{record.id}: '
                self.titles.append(
                    title + f'чистый доход = {record.net_income:.2f} ден. ед./га'
                )
                self.titles.append(
                    title + f'валовой доход = {record.gross_income:.2f} ден. ед./га'
                )
                positions.append(position + 0.2)
                labels.append(f'{record.culture}, {record.year}, №{record.id}')
                position = position + 1
            ax.set_yticks(positions)
            ax.set_yticklabels(labels, fontsize=8)
            ax.set_xlabel('Доход на 1 га, ден. ед.')
            ax.set_title('Чистый и валовой доход')
            ax.legend([net_bar, gross_bar], ['Чистый доход', 'Валовой доход'])
            ax.axvline(0, color='black', linewidth=0.7)
        self.canvas.draw()

    def on_click(self, event):
        if event.inaxes is None:
            return
        for i in range(len(self.bars)):
            if self.bars[i].contains(event)[0]:
                self.window().setWindowTitle(self.titles[i])
                break

    def on_move(self, event):
        self.canvas.setCursor(Qt.ArrowCursor)
        if event.inaxes is None:
            return
        for bar in self.bars:
            if bar.contains(event)[0]:
                self.canvas.setCursor(Qt.PointingHandCursor)
                break
