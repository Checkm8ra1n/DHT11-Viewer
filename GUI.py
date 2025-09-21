# -*- coding: utf-8 -*-

from PySide6.QtCore import QCoreApplication, QRect, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication, QComboBox, QLCDNumber, QLabel, QMainWindow, QMenuBar, QStatusBar, QWidget

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 400)  # dimensione finestra
        MainWindow.setMinimumSize(500, 400)
        MainWindow.setMaximumSize(800, 600)
        font = QFont()
        font.setFamilies(["Arial"])
        font.setPointSize(16)
        MainWindow.setFont(font)

        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Titolo
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName("label")
        self.label.setGeometry(QRect(50, 10, 400, 60))
        font_title = QFont()
        font_title.setFamilies(["Arial Black"])
        font_title.setPointSize(28)
        font_title.setBold(True)
        self.label.setFont(font_title)
        self.label.setAlignment(Qt.AlignCenter)

        # Temperatura
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName("label_2")
        self.label_2.setGeometry(QRect(50, 90, 150, 30))
        font_label = QFont()
        font_label.setPointSize(14)
        font_label.setBold(True)
        self.label_2.setFont(font_label)

        self.lcdNumber = QLCDNumber(self.centralwidget)
        self.lcdNumber.setObjectName("lcdNumber")
        self.lcdNumber.setGeometry(QRect(210, 90, 120, 40))

        self.comboBox = QComboBox(self.centralwidget)
        self.comboBox.addItem("C°")
        self.comboBox.addItem("F°")
        self.comboBox.setObjectName("comboBox_units")
        self.comboBox.setGeometry(QRect(340, 90, 80, 30))

        # Umidità
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName("label_3")
        self.label_3.setGeometry(QRect(50, 150, 150, 30))
        self.label_3.setFont(font_label)

        self.lcdNumber_2 = QLCDNumber(self.centralwidget)
        self.lcdNumber_2.setObjectName("lcdNumber_2")
        self.lcdNumber_2.setGeometry(QRect(210, 150, 120, 40))

        # Porta seriale
        self.comboBox_ports = QComboBox(self.centralwidget)
        self.comboBox_ports.setObjectName("comboBox_ports")
        self.comboBox_ports.setGeometry(QRect(50, 220, 200, 30))

        MainWindow.setCentralWidget(self.centralwidget)

        # Menu e status bar
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName("menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 24))
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", "DHT11 Viewer", None))
        self.label.setText(QCoreApplication.translate("MainWindow", "DHT11 Dashboard", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", "Temperature", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", "Humidity", None))
