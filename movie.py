from dataclasses import dataclass

@dataclass
class Movie:
    title: str
    year: int
    genre: str
    status: str
    rating: float | None = None
    notes: str = ""

    def to_row(self) -> dict[str, str]:
        return {
            "title": self.title,
            "year": str(self.year),
            "genre": self.genre,
            "status": self.status,
            "rating": "" if self.rating is None else str(self.rating),
            "notes": self.notes,
        }
