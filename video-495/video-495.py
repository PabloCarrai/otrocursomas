import sys
from PyQt5.QtWidgets import QApplication, QDialog, QColorDialog
from video495 import Ui_SelectorColor


class AplicacionSelectorColor(QDialog):
    def __init__(self):
        super().__init__()
        self.inicializarGui()

    def inicializarGui(self):
        self.ui = Ui_SelectorColor()
        self.ui.setupUi(self)

        self.ui.btn_seleccionar_color.clicked.connect(self.cambiar_color)

    def cambiar_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.ui.frm_color_seleccionado.setStyleSheet(
                f"QWidget {{ background-color: {color.name()}; }}"
            )
            self.ui.lbl_color_seleccionar.setText(str(color.name()))


def main():
    app = QApplication(sys.argv)
    ventana = AplicacionSelectorColor()
    ventana.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
