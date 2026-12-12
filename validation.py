from datetime import date
from constants import GENRES, MAX_RATING, MAX_TITLE_LENGTH, MIN_YEAR, STATUSES
from movie import Movie

def validate_title(raw_title: str) -> str:
    title = raw_title.strip()
    if not title:
        raise ValueError("Title is required.")
    if len(title) > MAX_TITLE_LENGTH:
        raise ValueError(f"Title must be {MAX_TITLE_LENGTH} characters or fewer.")
    return title


def validate_year(raw_year: str) -> int:
    try:
        year = int(raw_year.strip())
    except ValueError:
        raise ValueError("Year must be a whole number, such as 1999.") from None
    latest_year = date.today().year + 5
    if not MIN_YEAR <= year <= latest_year:
        raise ValueError(f"Year must be between {MIN_YEAR} and {latest_year}.")
    return year


def validate_choice(raw_value: str, options: tuple[str, ...], label: str) -> str:
    if raw_value not in options:
        raise ValueError(f"{label} must be one of: {', '.join(options)}.")
    return raw_value


def validate_rating(raw_rating: str, status: str) -> float | None:
    text = raw_rating.strip()
    if not text:
        if status == "Watched":
            raise ValueError("Please rate movies marked as Watched.")
        return None
    try:
        rating = float(text)
    except ValueError:
        raise ValueError("Rating must be a number, such as 8.5.") from None
    if not 0 <= rating <= MAX_RATING:
        raise ValueError(f"Rating must be between 0 and {MAX_RATING:g}.")
    return round(rating, 1)


def build_movie(title: str, year: str, genre: str, status: str, rating: str, notes: str) -> Movie:
    clean_status = validate_choice(status, STATUSES, "Status")
    return Movie(
        title=validate_title(title),
        year=validate_year(year),
        genre=validate_choice(genre, GENRES, "Genre"),
        status=clean_status,
        rating=validate_rating(rating, clean_status),
        notes=notes.strip(),
    )
