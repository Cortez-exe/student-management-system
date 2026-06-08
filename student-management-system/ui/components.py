from PyQt5.QtWidgets import QLineEdit, QPushButton

class Input:
    @staticmethod
    def create(placeholder):
        f = QLineEdit()
        f.setPlaceholderText(placeholder)
        return f


class Button:
    @staticmethod
    def create(text, fn):
        b = QPushButton(text)
        b.clicked.connect(fn)
        return b