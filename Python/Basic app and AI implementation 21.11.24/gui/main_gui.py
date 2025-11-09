import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6 import uic
from fonte.llm import llmodel

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('gui\\main_gui_base.ui', self)

        self.home_button.clicked.connect(self.change_to_home_menu)
        self.treino_button.clicked.connect(self.change_to_treino_main)
        self.exercicio_button.clicked.connect(self.change_to_exercicio_main)
        self.llama_button.clicked.connect(self.change_to_llama_main)



    def test_button(self):
        print("Button clicked!")
    
    def change_to_home_menu(self):
        self.window_widget.setCurrentWidget(self.home_page)

    def change_to_treino_main(self):
        self.window_widget.setCurrentWidget(self.treino_page)

    def change_to_exercicio_main(self):
        self.window_widget.setCurrentWidget(self.exercicio_page)

    def change_to_llama_main(self):
        self.llama_enter_input_button.setEnabled(False)
        self.window_widget.setCurrentWidget(self.llama_page)
        self.llama_output_panel.setText('Carregando . . .')        
        llama = llmodel
        self.llama_output_panel.setText('Pronto para uso')        
        self.llama_enter_input_button.setEnabled(True)
        
        prompt = self.input_panel.toPlainText()
        
        

        
        
        

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())
