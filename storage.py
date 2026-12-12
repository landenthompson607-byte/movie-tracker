
import csv
from pathlib import Path
from constants import CSV_FIELDS
from movie import Movie
from validation import build_movie

class StorageError(Exception):
     """Raised when the data file cannot be read or written."""
def load_movies(path: Path) -> tuple[list[Movie], int]:
    if not path.exists():
        return [], 0
    movies: list[Movie] = []
    skipped = 0
    try:
        with path.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    movies.append(build_movie(*(row.get(field) or "" for field in CSV_FIELDS)))
                except ValueError:
                    skipped += 1
    except (OSError, csv.Error, UnicodeDecodeError) as error:
        raise StorageError(f"Could not read {path.name}: {error}") from error
    return movies, skipped


def save_movies(path: Path, movies: list[Movie]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            writer.writerows(movie.to_row() for movie in movies)
    except OSError as error:
        raise StorageError(f"Could not save {path.name}: {error}") from error
