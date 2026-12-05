import sys
from PyQt5.QtWidgets import QApplication, QDialog, QFontDialog
from video496 import Ui_SelectorFuente


class AplicacionSelectorFuente(QDialog):
    def __init__(self):
        super().__init__()
        self.inicializarGui()

    def inicializarGui(self):
        self.ui = Ui_SelectorFuente()
        self.ui.setupUi(self)

        self.ui.txt_contenido.setText("Python es tremendo")

        self.ui.btn_seleccionar_fuente.clicked.connect(self.seleccionar_fuente)

    def seleccionar_fuente(self):
        fuente, ok = QFontDialog.getFont()
        if ok:
            self.ui.txt_contenido.setFont(fuente)


def main():
    app = QApplication(sys.argv)
    ventana = AplicacionSelectorFuente()
    ventana.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
