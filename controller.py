from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMessageBox, QTableWidgetItem
from constants import GENRES, STATUSES
from gui import MovieTrackerView
from movie import Movie
from storage import StorageError, load_movies, save_movies
from validation import build_movie
DATA_FILE: Path = Path(__file__).parent / "data" / "movies.csv"

class MovieTrackerController:
    def __init__(self, view: MovieTrackerView) -> None:
        self.view: MovieTrackerView = view
        self.movies: list[Movie] = []
        self.selected_index: int | None = None
        self._setup_widgets()
        self._connect_signals()
        self._load_data()
        self._refresh_table()

    def _setup_widgets(self) -> None:
        self.view.genreCombo.addItems(GENRES)
        self.view.statusCombo.addItems(STATUSES)
        self.view.statusFilterCombo.addItems(["All", *STATUSES])

    def _connect_signals(self) -> None:
        self.view.searchEdit.textChanged.connect(self._refresh_table)
        self.view.statusFilterCombo.currentTextChanged.connect(self._refresh_table)
        self.view.movieTable.itemSelectionChanged.connect(self._on_select)
        self.view.addButton.clicked.connect(self._add_movie)
        self.view.updateButton.clicked.connect(self._update_movie)
        self.view.deleteButton.clicked.connect(self._delete_movie)
        self.view.clearButton.clicked.connect(self._clear_form)

    def _load_data(self) -> None:
        try:
            self.movies, skipped = load_movies(DATA_FILE)
        except StorageError as error:
            QMessageBox.critical(self.view, "Load error", str(error))
            return
        if skipped:
            QMessageBox.warning(self.view, "Some rows skipped", f"{skipped} invalid row(s) in the data file were ignored.")

    def _persist(self) -> bool:
        try:
            save_movies(DATA_FILE, self.movies)
        except StorageError as error:
            QMessageBox.critical(self.view, "Save error", f"{error}\nYour latest change is not saved to disk.")
            return False
        return True

    def _visible_movies(self) -> list[tuple[int, Movie]]:
        query = self.view.searchEdit.text().strip().lower()
        status = self.view.statusFilterCombo.currentText()
        return [(i, m) for i, m in enumerate(self.movies)
                if (status in ("All", "") or m.status == status)
                and (query in m.title.lower() or query in m.genre.lower())]

    def _refresh_table(self, _value: str = "") -> None:
        rows = self._visible_movies()
        table = self.view.movieTable
        table.setSortingEnabled(False)
        table.setRowCount(len(rows))
        for row, (index, movie) in enumerate(rows):
            title_item = QTableWidgetItem(movie.title)
            title_item.setData(Qt.ItemDataRole.UserRole, index)
            year_item = QTableWidgetItem()
            year_item.setData(Qt.ItemDataRole.DisplayRole, movie.year)
            rating_item = QTableWidgetItem()
            if movie.rating is not None:
                rating_item.setData(Qt.ItemDataRole.DisplayRole, movie.rating)
            items = (title_item, year_item, QTableWidgetItem(movie.genre),
                     QTableWidgetItem(movie.status), rating_item)
            for column, item in enumerate(items):
                table.setItem(row, column, item)
        table.setSortingEnabled(True)
        self.view.statusbar.showMessage(f"Showing {len(rows)} of {len(self.movies)} movies")

    def _on_select(self) -> None:
        selection_model = self.view.movieTable.selectionModel()
        selected_rows = selection_model.selectedRows() if selection_model is not None else []
        if not selected_rows:
            return
        title_item = self.view.movieTable.item(selected_rows[0].row(), 0)
        if title_item is None:
            return
        index: int = title_item.data(Qt.ItemDataRole.UserRole)
        self.selected_index = index
        movie = self.movies[index]
        self.view.titleEdit.setText(movie.title)
        self.view.yearEdit.setText(str(movie.year))
        self.view.genreCombo.setCurrentText(movie.genre)
        self.view.statusCombo.setCurrentText(movie.status)
        self.view.ratingEdit.setText("" if movie.rating is None else str(movie.rating))
        self.view.notesEdit.setPlainText(movie.notes)

    def _read_form(self) -> Movie | None:
        try:
            return build_movie(self.view.titleEdit.text(), self.view.yearEdit.text(),
                               self.view.genreCombo.currentText(), self.view.statusCombo.currentText(),
                               self.view.ratingEdit.text(), self.view.notesEdit.toPlainText())
        except ValueError as error:
            QMessageBox.critical(self.view, "Invalid input", str(error))
            return None

    def _is_duplicate(self, movie: Movie, ignore_index: int | None = None) -> bool:
        return any(i != ignore_index and m.title.lower() == movie.title.lower() and m.year == movie.year
                   for i, m in enumerate(self.movies))

    def _add_movie(self) -> None:
        movie = self._read_form()
        if movie is None:
            return
        if self._is_duplicate(movie):
            QMessageBox.warning(self.view, "Duplicate", "That title and year are already in your list.")
            return
        self.movies.append(movie)
        self._persist()
        self._clear_form()
        self._refresh_table()

    def _update_movie(self) -> None:
        if self.selected_index is None:
            QMessageBox.information(self.view, "No selection", "Select a movie in the table first.")
            return
        movie = self._read_form()
        if movie is None:
            return
        if self._is_duplicate(movie, ignore_index=self.selected_index):
            QMessageBox.warning(self.view, "Duplicate", "Another entry already has that title and year.")
            return
        self.movies[self.selected_index] = movie
        self._persist()
        self._refresh_table()

    def _delete_movie(self) -> None:
        if self.selected_index is None:
            QMessageBox.information(self.view, "No selection", "Select a movie in the table first.")
            return
        title = self.movies[self.selected_index].title
        answer = QMessageBox.question(self.view, "Delete movie", f'Delete "{title}"?')
        if answer != QMessageBox.StandardButton.Yes:
            return
        del self.movies[self.selected_index]
        self._persist()
        self._clear_form()
        self._refresh_table()

    def _clear_form(self) -> None:
        self.selected_index = None
        self.view.titleEdit.clear()
        self.view.yearEdit.clear()
        self.view.ratingEdit.clear()
        self.view.notesEdit.clear()
        self.view.genreCombo.setCurrentIndex(0)
        self.view.statusCombo.setCurrentIndex(0)
        self.view.movieTable.clearSelection()
