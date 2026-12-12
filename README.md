# Movie Tracker

A desktop movie watchlist application built with Python and PyQt6. Track each title's year, genre, watch status, optional rating, and notes. Search by title or genre and filter by status.

## Requirements

- Python 3.10 or later
- PyQt6

## Run

```powershell
python -m pip install -r requirements.txt
python main.py
```

The app starts with an empty watchlist. It creates `data/movies.csv` the first time you save a movie. Your watchlist is local to your computer and is excluded from Git by `.gitignore`.

## Project files

- `main.py` starts the application.
- `gui.py` defines the PyQt6 interface.
- `controller.py` connects the interface to the movie actions.
- `movie.py`, `validation.py`, and `storage.py` hold the movie model, input checks, and CSV storage.
- `constants.py` contains the available genres, statuses, and validation limits.

No license was selected for this project.
