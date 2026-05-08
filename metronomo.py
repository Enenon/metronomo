import pygame
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QPainter, QColor, QBrush, QPen, QPolygon
# from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog, QVBoxLayout, QLabel, QSizePolicy
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import QPolygonF
from PyQt5.QtCore import *

from time import sleep
from os import path

soundpath = path.dirname(path.realpath(__file__))

pygame.mixer.init()
mixer = pygame.mixer.music
mixer.load(path.join(soundpath, 'sound.ogg'))

volume = 70
mixer.set_volume(volume / 100)

class Janela(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Metrônomo")
        self.setGeometry(100, 100, 200, 200)
        self.ligado = False
        self.centralwidget = QWidget(self)
        self.setCentralWidget(self.centralwidget)
        self.layout = QVBoxLayout(self.centralwidget)
        layout_shape = QFormLayout()
        self.line_bpm = QLineEdit(self)
        self.line_bpm.setText('120') # bpm padrão de 120
        self.line_bpm.setMinimumHeight(40)
        layout_shape.addRow("BPM:", self.line_bpm)
        self.line_volume = QLineEdit(self)
        self.line_volume.setText('70') # volume padrão de 70
        self.line_volume.setMinimumHeight(40)
        layout_shape.addRow("Volume:", self.line_volume)
        layout_shape.setContentsMargins(10, 10, 10, 10)
        layout_shape.setSpacing(10)
        layout_shape.sizeHint()
        self.layout.addLayout(layout_shape)
        self.button = QPushButton("Iniciar Metrônomo", self)

        self.button.clicked.connect(self.iniciar_metronomo)
        self.layout.addWidget(self.button)
        self.show()

    def iniciar_metronomo(self):
        global timer, volume
        if self.ligado:
            self.timer.stop()
            mixer.stop()
            self.ligado = False
            self.button.setText("Iniciar Metrônomo")
        else:
            try:
                timer = int(self.line_bpm.text())
                volume = int(self.line_volume.text())
                mixer.set_volume(volume / 100)
                self.timer = QtCore.QTimer()
                self.timer.timeout.connect(self.clicke) # chama a função de treino a cada 200ms (5 vezes por segundo)
                self.timer.start(int (60 / timer * 1000)) # converte BPM para milissegundos

                self.ligado = True
                self.button.setText("Parar Metrônomo")

            except ValueError:
                print("Por favor, insira valores válidos para BPM e Volume.")

    def clicke(self):
        mixer.play()

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    janela = Janela()
    app.exec_()


