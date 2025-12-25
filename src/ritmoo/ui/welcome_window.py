from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton
)

class WelcomeDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Welcome")

        self.username = None 

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Hey There! Set your username twin!"))
        self.input = QLineEdit()
        self.input.setPlaceholderText("Your Name")
        layout.addWidget(self.input)

        submit_btn = QPushButton("Continue")
        submit_btn.clicked.connect(self._submit)
        layout.addWidget(submit_btn)

    def _submit(self):
        text = self.input.text().strip()
        if not text:
            return
        if text:
            self.username = text
            self.accept()
