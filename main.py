import sys
import mysql.connector
from PyQt5 import QtWidgets, uic

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="phdesk_db"
)
cursor = db.cursor()
print("Connected sa database!")

app = QtWidgets.QApplication(sys.argv)
window = uic.loadUi("phdesk_form.ui")


def load_data():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    window.tableStudents.setRowCount(len(rows))
    for r in range(len(rows)):
        for c in range(3):
            window.tableStudents.setItem(r, c, QtWidgets.QTableWidgetItem(str(rows[r][c])))


def save_data():
    name = window.txtName.text()
    course = window.txtCourse.text()
    sql = "INSERT INTO students (name, course) VALUES (%s, %s)"
    cursor.execute(sql, (name, course))
    db.commit()
    QtWidgets.QMessageBox.information(window, "PHdesk", "Saved!")
    window.txtName.clear()
    window.txtCourse.clear()
    load_data()


window.btnSave.clicked.connect(save_data)
load_data()
window.show()
sys.exit(app.exec_())
