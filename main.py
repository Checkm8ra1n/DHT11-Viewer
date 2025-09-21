import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QTimer
from GUI import Ui_MainWindow
from read import SerialReader

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.reader = SerialReader()

        # Popola comboBox con porte disponibili
        self.ui.comboBox_ports.clear()
        for port in self.reader.list_ports():
            self.ui.comboBox_ports.addItem(port)

        self.ui.comboBox_ports.currentIndexChanged.connect(self.change_port)

        # Timer per aggiornare LCD
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_gui)
        self.timer.start(2000)

    def change_port(self):
        port = self.ui.comboBox_ports.currentText()
        success = self.reader.open_port(port)
        if not success:
            print(f"Non riesco ad aprire la porta {port}")

    def update_gui(self):
        temperature, humidity = self.reader.read_dht_serial()
        if temperature is not None and humidity is not None:
            if self.ui.comboBox.currentText() == "C°":
                temp_display = temperature
            else:
                temp_display = temperature * 9 / 5 + 32
            self.ui.lcdNumber.display(f"{temp_display:.1f}")
            self.ui.lcdNumber_2.display(f"{humidity:.1f}")
        else:
            self.ui.lcdNumber.display("--")
            self.ui.lcdNumber_2.display("--")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
