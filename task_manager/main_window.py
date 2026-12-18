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
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        self.setWindowTitle("Менеджер задач (0)")
        self.resize(500, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.new_task_label = QLabel("Новая Задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название Задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.done_button = QPushButton("Выполнено")
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить Все")
        self.count_label = QLabel("Всего Задач: 0 (Выполнено: 0)")

        main_layout = QVBoxLayout(central_widget)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.done_button)
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout.addWidget(self.new_task_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.count_label)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)
        self.done_button.clicked.connect(self.task_done)
        self.task_list.itemDoubleClicked.connect(self.task_done)
    
    def clear_tasks(self):
        if self.task_list.count() == 0:
            QMessageBox.information(self, "Информация", "Список задач уже пуст")
            return

        reply = QMessageBox.question(self,
            "Подтверждение очистки",
            "Вы уверены, что хотите очистить весь список задач?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_counter()

    def add_task(self):
        task_text = self.task_input.text().strip()

        if task_text:
            self.task_list.addItem(task_text)
            self.task_input.clear()
            self.update_counter()
        else:
            QMessageBox.warning(self, "Предупреждение", "Введите задачу.")

    def task_done(self):
        item = self.task_list.currentItem()
        if item is None:
            QMessageBox.warning(self, "Предупреждение",
                "Выберите задачу для отметки.")
            return

        font = item.font()
        is_done = not font.strikeOut()
        font.setStrikeOut(is_done)
        item.setFont(font)

        if is_done:
            item.setForeground(Qt.GlobalColor.red)
        else:
            item.setForeground(Qt.GlobalColor.black)

        self.update_counter()

    def delete_task(self):
        current_row = self.task_list.currentRow()

        if current_row == -1:
            QMessageBox.warning(self, "Предупреждение", "Выберите задачу для удаления.")
            return
        
        reply = QMessageBox.question(self, "Подтверждение удаления",
            "Вы уверены, что хотите удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(current_row)
            self.update_counter()

    def update_counter(self):
        count = self.task_list.count()
        completed = 0
        for i in range(count):
            if self.task_list.item(i).font().strikeOut():
                completed += 1

        self.count_label.setText(f"Всего Задач: {count}, (Выполнено: {completed})")
        self.setWindowTitle(f"Менеджер задач ({count})")
            
