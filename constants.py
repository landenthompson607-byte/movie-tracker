STATUSES: tuple[str, ...] = ("Want to Watch", "Watching", "Watched")
GENRES: tuple[str, ...] = (
    "Action", "Animation", "Comedy", "Documentary", "Drama",
    "Horror", "Romance", "Sci-Fi", "Thriller", "Other",
)
CSV_FIELDS: tuple[str, ...] = ("title", "year", "genre", "status", "rating", "notes")
MIN_YEAR: int = 1888
MAX_RATING: float = 10.0
MAX_TITLE_LENGTH: int = 100
