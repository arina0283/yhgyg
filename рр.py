from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QListWidget, QTextEdit, QLineEdit, QPushButton, QLabel, QFrame
)
from PyQt5.QtCore import Qt
import json

app = QApplication([])

window = QWidget()
window.resize(1000, 700)
window.setWindowTitle('Путеводитель')


title = QLabel(" Путеводитель по странам")
title.setAlignment(Qt.AlignCenter)

list_countries = QListWidget()

text_countries = QTextEdit()
text_countries.setPlaceholderText("Описание страны...")

name_countries = QLineEdit()
name_countries.setPlaceholderText('Введите название страны...')

add_country_button = QPushButton(' Добавить')
del_country_button = QPushButton(' Удалить')
edit_country_button = QPushButton(' Изменить')

main_layout = QHBoxLayout()
left_layout = QVBoxLayout()
right_layout = QVBoxLayout()
buttons_layout = QHBoxLayout()


left_layout.addWidget(QLabel("Список стран"))
left_layout.addWidget(list_countries)


right_layout.addWidget(title)
right_layout.addWidget(text_countries)
right_layout.addWidget(name_countries)

buttons_layout.addWidget(add_country_button)
buttons_layout.addWidget(edit_country_button)
buttons_layout.addWidget(del_country_button)

right_layout.addLayout(buttons_layout)


line = QFrame()
line.setFrameShape(QFrame.VLine)
line.setStyleSheet("color: gray")

main_layout.addLayout(left_layout, 3)
main_layout.addWidget(line)
main_layout.addLayout(right_layout, 7)

window.setLayout(main_layout)


window.setStyleSheet("""
QWidget {
    background-color: #1e1e1e;
    color: #ffffff;
    font-family: Arial;
    font-size: 16px;
}

QListWidget, QTextEdit, QLineEdit {
    background-color: #2b2b2b;
    border: 1px solid #444;
    padding: 8px;
    border-radius: 8px;
}

QPushButton {
    background-color: #3a3a3a;
    border-radius: 8px;
    padding: 8px;
}

QPushButton:hover {
    background-color: #505050;
}

QLabel {
    font-size: 18px;
}
""")

try:
    with open('countries_guide.json', 'r', encoding='utf-8') as file:
        countries = json.load(file)
        for country in countries:
            list_countries.addItem(country)
except:
    countries = {}

window.show()
app.exec()