import sys
import tempfile
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QHeaderView, QLineEdit, QMainWindow, QPlainTextEdit,
    QPushButton, QStatusBar, QTableWidget,
)

UI_XML: str = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect><x>0</x><y>0</y><width>1000</width><height>600</height></rect>
  </property>
  <property name="windowTitle">
   <string>Movie Tracker</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <layout class="QHBoxLayout" name="mainLayout">
    <item>
     <layout class="QVBoxLayout" name="leftLayout">
      <item>
       <layout class="QHBoxLayout" name="toolbarLayout">
        <item>
         <widget class="QLineEdit" name="searchEdit">
          <property name="placeholderText"><string>Search title or genre...</string></property>
          <property name="clearButtonEnabled"><bool>true</bool></property>
         </widget>
        </item>
        <item>
         <widget class="QLabel" name="filterLabel">
          <property name="text"><string>Status:</string></property>
         </widget>
        </item>
        <item>
         <widget class="QComboBox" name="statusFilterCombo"/>
        </item>
       </layout>
      </item>
      <item>
       <widget class="QTableWidget" name="movieTable">
        <property name="editTriggers"><set>QAbstractItemView::NoEditTriggers</set></property>
        <property name="alternatingRowColors"><bool>true</bool></property>
        <property name="selectionMode"><enum>QAbstractItemView::SingleSelection</enum></property>
        <property name="selectionBehavior"><enum>QAbstractItemView::SelectRows</enum></property>
        <property name="sortingEnabled"><bool>true</bool></property>
        <attribute name="verticalHeaderVisible"><bool>false</bool></attribute>
        <column><property name="text"><string>Title</string></property></column>
        <column><property name="text"><string>Year</string></property></column>
        <column><property name="text"><string>Genre</string></property></column>
        <column><property name="text"><string>Status</string></property></column>
        <column><property name="text"><string>Rating</string></property></column>
       </widget>
      </item>
     </layout>
    </item>
    <item>
     <widget class="QGroupBox" name="detailsGroup">
      <property name="minimumSize"><size><width>310</width><height>0</height></size></property>
      <property name="title"><string>Movie Details</string></property>
      <layout class="QVBoxLayout" name="detailsLayout">
       <item>
        <layout class="QFormLayout" name="formLayout">
         <item row="0" column="0"><widget class="QLabel" name="titleLabel"><property name="text"><string>Title</string></property></widget></item>
         <item row="0" column="1"><widget class="QLineEdit" name="titleEdit"/></item>
         <item row="1" column="0"><widget class="QLabel" name="yearLabel"><property name="text"><string>Year</string></property></widget></item>
         <item row="1" column="1"><widget class="QLineEdit" name="yearEdit"/></item>
         <item row="2" column="0"><widget class="QLabel" name="genreLabel"><property name="text"><string>Genre</string></property></widget></item>
         <item row="2" column="1"><widget class="QComboBox" name="genreCombo"/></item>
         <item row="3" column="0"><widget class="QLabel" name="statusLabel"><property name="text"><string>Status</string></property></widget></item>
         <item row="3" column="1"><widget class="QComboBox" name="statusCombo"/></item>
         <item row="4" column="0"><widget class="QLabel" name="ratingLabel"><property name="text"><string>Rating (0-10)</string></property></widget></item>
         <item row="4" column="1"><widget class="QLineEdit" name="ratingEdit"/></item>
         <item row="5" column="0"><widget class="QLabel" name="notesLabel"><property name="text"><string>Notes</string></property></widget></item>
         <item row="5" column="1"><widget class="QPlainTextEdit" name="notesEdit"/></item>
        </layout>
       </item>
       <item>
        <layout class="QHBoxLayout" name="buttonLayout">
         <item><widget class="QPushButton" name="addButton"><property name="text"><string>Add</string></property></widget></item>
         <item><widget class="QPushButton" name="updateButton"><property name="text"><string>Update</string></property></widget></item>
         <item><widget class="QPushButton" name="deleteButton"><property name="text"><string>Delete</string></property></widget></item>
         <item><widget class="QPushButton" name="clearButton"><property name="text"><string>Clear</string></property></widget></item>
        </layout>
       </item>
      </layout>
     </widget>
    </item>
   </layout>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
 </widget>
 <resources/>
 <connections/>
</ui>
"""

class MovieTrackerView(QMainWindow):
    searchEdit: QLineEdit
    statusFilterCombo: QComboBox
    movieTable: QTableWidget
    titleEdit: QLineEdit
    yearEdit: QLineEdit
    genreCombo: QComboBox
    statusCombo: QComboBox
    ratingEdit: QLineEdit
    notesEdit: QPlainTextEdit
    addButton: QPushButton
    updateButton: QPushButton
    deleteButton: QPushButton
    clearButton: QPushButton
    statusbar: QStatusBar

    def __init__(self) -> None:
        super().__init__()
        with tempfile.TemporaryDirectory() as folder:
            ui_path = Path(folder) / "movie_tracker.ui"
            ui_path.write_text(UI_XML, encoding="utf-8")
            uic.loadUi(str(ui_path), self)
        header = self.movieTable.horizontalHeader()
        if header is not None:
            header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.movieTable.sortByColumn(0, Qt.SortOrder.AscendingOrder)

def main() -> None:
    app = QApplication(sys.argv)
    window = MovieTrackerView()
    window.statusbar.showMessage("Layout preview only - no controller attached")
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
