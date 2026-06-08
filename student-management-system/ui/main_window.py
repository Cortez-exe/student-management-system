from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from services.student_service import StudentService
from services.analytics_service import AnalyticsService
from services.import_export_service import ImportExportService
from utils.validators import Validators

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Management System")
        self.setGeometry(200, 100, 900, 600)

        self.service = StudentService()

        self.init_ui()
        self.load_table()

    def init_ui(self):

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Name", "Age", "Course", "Year", "Avg"]
        )
        self.table.cellClicked.connect(self.select_row)
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setHighlightSections(False)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)

        self.id = QLineEdit()
        self.name = QLineEdit()
        self.age = QLineEdit()
        self.course = QLineEdit()
        self.year = QLineEdit()
        self.avg = QLineEdit()

        title = QLabel("Student Management")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignLeft)

        subtitle = QLabel("A clean, minimal student dashboard.")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignLeft)

        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignLeft)
        form.setFormAlignment(Qt.AlignLeft | Qt.AlignTop)
        form.setHorizontalSpacing(20)
        form.setVerticalSpacing(14)
        form.addRow("ID", self.id)
        form.addRow("Name", self.name)
        form.addRow("Age", self.age)
        form.addRow("Course", self.course)
        form.addRow("Year", self.year)
        form.addRow("Avg", self.avg)

        add = QPushButton("Add")
        update = QPushButton("Update")
        delete = QPushButton("Delete")

        import_btn = QPushButton("Import CSV")
        csv_btn = QPushButton("Export CSV")
        excel_btn = QPushButton("Export Excel")

        add.clicked.connect(self.add)
        update.clicked.connect(self.update)
        delete.clicked.connect(self.delete)

        import_btn.clicked.connect(self.import_csv)
        csv_btn.clicked.connect(self.export_csv)
        excel_btn.clicked.connect(self.export_excel)

        add.setObjectName("primaryButton")
        update.setObjectName("secondaryButton")
        delete.setObjectName("secondaryButton")
        import_btn.setObjectName("secondaryButton")
        csv_btn.setObjectName("secondaryButton")
        excel_btn.setObjectName("secondaryButton")

        btns = QHBoxLayout()
        btns.setSpacing(10)
        btns.addWidget(add)
        btns.addWidget(update)
        btns.addWidget(delete)

        files = QHBoxLayout()
        files.setSpacing(10)
        files.addWidget(import_btn)
        files.addWidget(csv_btn)
        files.addWidget(excel_btn)

        self.analytics = QLabel()
        self.analytics.setObjectName("analytics")
        self.analytics.setText("No data")
        self.analytics.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        left = QVBoxLayout()
        left.setSpacing(18)
        left.addWidget(title)
        left.addWidget(subtitle)
        left.addLayout(form)
        left.addLayout(btns)
        left.addLayout(files)
        left.addWidget(self.analytics)
        left.addStretch(1)

        left_container = QWidget()
        left_container.setLayout(left)
        left_container.setObjectName("panel")

        layout = QHBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        layout.addWidget(left_container, 35)
        layout.addWidget(self.table, 65)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f2f2f7;
            }
            QWidget {
                color: #1d1d1f;
                font-family: "Helvetica Neue", "Segoe UI", Arial, sans-serif;
                font-size: 12pt;
            }
            QLabel#title {
                font-size: 20pt;
                font-weight: 700;
                color: #1d1d1f;
                margin-bottom: 2px;
            }
            QLabel#subtitle {
                color: #6e6e73;
                font-size: 10.5pt;
                margin-bottom: 20px;
            }
            #panel {
                background-color: rgba(255, 255, 255, 0.96);
                border: 1px solid rgba(0, 0, 0, 0.06);
                border-radius: 22px;
                padding: 28px;
                box-shadow: 0px 20px 60px rgba(0, 0, 0, 0.05);
            }
            QTableWidget {
                background-color: #ffffff;
                border: none;
                border-radius: 18px;
                gridline-color: #efeff4;
                selection-background-color: #e6e6f0;
                alternate-background-color: #f9f9fb;
            }
            QTableWidget::item {
                padding: 14px;
            }
            QTableWidget::item:selected {
                background-color: #e6e6f0;
                color: #1d1d1f;
            }
            QHeaderView::section {
                background-color: transparent;
                color: #3c3c43;
                border: none;
                padding: 14px 10px;
                font-weight: 600;
            }
            QHeaderView::section:horizontal {
                border-bottom: 1px solid #efeff4;
            }
            QLineEdit {
                background-color: #f7f7f7;
                border: 1px solid #e4e4e7;
                border-radius: 12px;
                padding: 12px;
                min-height: 40px;
            }
            QLineEdit:focus {
                border: 1px solid #bebec3;
                background-color: #ffffff;
            }
            QPushButton {
                background-color: #ffffff;
                color: #1d1d1f;
                border: 1px solid #d2d2d7;
                border-radius: 14px;
                padding: 11px 18px;
                min-height: 38px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #f5f5f7;
            }
            QPushButton:pressed {
                background-color: #e8e8eb;
            }
            QPushButton#primaryButton {
                background-color: #1d1d1f;
                color: #ffffff;
                border: none;
                box-shadow: none;
            }
            QPushButton#primaryButton:hover {
                background-color: #323233;
            }
            QPushButton#secondaryButton {
                background-color: #ffffff;
            }
            QLabel#analytics {
                background-color: #fafafb;
                border: 1px solid #e4e4e7;
                border-radius: 16px;
                padding: 20px;
                min-height: 110px;
                color: #3c3c43;
                font-size: 11pt;
            }
        """)

    # ---------- FIXED CRUD ----------
    def add(self):
        student = self.get_form_data()

        error = Validators.validate_student(student, self.service.get_all())
        if error:
            QMessageBox.warning(self, "Error", error)
            return

        student["age"] = int(student["age"])
        student["year"] = int(student["year"])
        student["avg"] = float(student["avg"])

        self.service.add(student)
        self.load_table()

    def update(self):
        row = self.table.currentRow()
        if row < 0:
            return

        student = self.get_form_data()
        error = Validators.validate_student(student, self.service.get_all(), ignore_index=row)

        if error:
            QMessageBox.warning(self, "Error", error)
            return

        student["age"] = int(student["age"])
        student["year"] = int(student["year"])
        student["avg"] = float(student["avg"])

        self.service.update(row, student)
        self.load_table()

    def delete(self):
        row = self.table.currentRow()
        self.service.delete(row)
        self.load_table()

    # ---------- FIXED HELPERS ----------
    def get_form_data(self):
        return {
            "id": self.id.text(),
            "name": self.name.text(),
            "age": self.age.text(),
            "course": self.course.text(),
            "year": self.year.text(),
            "avg": self.avg.text()
        }

    def select_row(self, row):
        s = self.service.get_all()[row]
        self.id.setText(s["id"])
        self.name.setText(s["name"])
        self.age.setText(str(s["age"]))
        self.course.setText(s["course"])
        self.year.setText(str(s["year"]))
        self.avg.setText(str(s["avg"]))

    def load_table(self):
        data = self.service.get_all()

        self.table.setRowCount(len(data))

        for i, s in enumerate(data):
            self.table.setItem(i, 0, QTableWidgetItem(s["id"]))
            self.table.setItem(i, 1, QTableWidgetItem(s["name"]))
            self.table.setItem(i, 2, QTableWidgetItem(str(s["age"])))
            self.table.setItem(i, 3, QTableWidgetItem(s["course"]))
            self.table.setItem(i, 4, QTableWidgetItem(str(s["year"])))
            self.table.setItem(i, 5, QTableWidgetItem(str(s["avg"])))

        self.update_analytics()

    # ---------- IMPORT / EXPORT FIX ----------
    def import_csv(self):
        path, _ = QFileDialog.getOpenFileName(self, "Import CSV", "", "CSV (*.csv)")
        if path:
            data = ImportExportService.import_csv(path)
            for s in data:
                self.service.add(s)
            self.load_table()

    def export_csv(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export CSV", "", "CSV (*.csv)")
        if path:
            ImportExportService.export_csv(path, self.service.get_all())

    def export_excel(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export Excel", "", "Excel (*.xlsx)")
        if path:
            ImportExportService.export_excel(path, self.service.get_all())

    # ---------- ANALYTICS ----------
    def update_analytics(self):
        stats = AnalyticsService.compute(self.service.get_all())

        if not stats:
            self.analytics.setText("No data")
            return

        self.analytics.setText(
            f"Total: {stats['total']}\n"
            f"Average: {stats['average']:.2f}\n"
            f"Top: {stats['top']['name']} ({stats['top']['avg']})"
        )