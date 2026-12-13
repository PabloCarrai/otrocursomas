import sys
from PyQt5.QtWidgets import QApplication, QFileDialog, QMainWindow
from video497 import Ui_EditorTexto


class AplicacionEditorTexto(QMainWindow):
    def __init__(self):
        super().__init__()
        self.inicializarGui()

    def inicializarGui(self):
        self.ui = Ui_EditorTexto()
        self.ui.setupUi(self)

        self.ui.mni_abrir.triggered.connect(self.abrir)
        self.ui.mni_guardar.triggered.connect(self.guardar)
        self.ui.mni_salir.triggered.connect(self.salir)

    def abrir(self):
        archivo = QFileDialog.getOpenFileName(
            self, "Abrir archivo....", "/home/ed/Documentos", "Text files (.txt)"
        )
        if archivo[0]:
            with open(archivo[0], "rt") as f:
                contenido = f.read()
                self.ui.txt_contenido.insertPlainText(contenido)

    def guardar(self):
        optiones = QFileDialog.Options()
        optiones = QFileDialog.DontUseNativeDialog
        archivo, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar Archivo...",
            "/home/ed/Documento/",
            "Text files (.txt)",
            options=optiones,
        )

        with open(archivo, "wt") as f:
            f.write(self.ui.txt_contenido.toPlainText())

    def salir(self):
        sys.exit(0)


def main():
    app = QApplication(sys.argv)
    ventana = AplicacionEditorTexto()
    ventana.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
