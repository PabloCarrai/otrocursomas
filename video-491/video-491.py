import sys
from PyQt5.QtWidgets import QApplication, QDialog
from video491 import Ui_TablaLenguaje


class AplicacionTablaLenguajes(QDialog):
    def __init__(self):
        super().__init__()
        self.inicializarGui()

    def inicializarGui(self):
        self.ui = Ui_TablaLenguaje()
        self.ui.setupUi(self)


def main():
    app = QApplication(sys.argv)
    ventana = AplicacionTablaLenguajes()
    ventana.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
