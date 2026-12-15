from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
    QMessageBox
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        self.new_task_label = QLabel("Новая Задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название Задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить Все")
        self.count_label = QLabel("Всего Задач: 0")

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout.addWidget(self.new_task_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.count_label)

        self.add_button.clicked.connect(self.add_task)

    def add_task(self):
        task_text = self.task_input.text().strip()

        if task_text:
            self.task_list.addItem(task_text)
            self.task_input.clear()
        else:
            QMessageBox.warning(self, "Предупреждение", "Введите задачу.")
            
