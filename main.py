import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel
from PyQt5.QtCore import Qt
from input_tab import InputTab
from chart_tab import ChartTab


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Экономическая оценка культуры')
        self.resize(1000, 750)
        self.tabs = QTabWidget()
        self.input_tab = InputTab()
        self.chart_tab = ChartTab()
        self.tabs.addTab(self.input_tab, 'Ввод данных')
        self.tabs.addTab(self.chart_tab, 'Диаграмма')
        self.setCentralWidget(self.tabs)
        self.tabs.currentChanged.connect(self.change_tab)
        self.name_label = QLabel('Разработчик: Топильский Д.А.')
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)

    def change_tab(self, index):
        if index == 1:
            self.chart_tab.draw()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
