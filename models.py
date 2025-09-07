# models.py
from dataclasses import dataclass
from typing import Optional, Literal, Dict, Any

PublicationType = Literal["book", "magazine", "illustration"]

@dataclass
class Publication:
    title: str
    year: int
    readable: bool = True
    id: Optional[int] = None
    type: PublicationType = "book"  # se sobreescribe en subclases

    def to_record(self) -> Dict[str, Any]:
        raise NotImplementedError

@dataclass
class Book(Publication):
    author: str = ""
    genre: str = ""

    def __post_init__(self):
        self.type = "book"

    def to_record(self) -> Dict[str, Any]:
        return {
            "type": self.type,
            "title": self.title,
            "year": self.year,
            "readable": 1 if self.readable else 0,
            "author": self.author,
            "genre": self.genre,
            "edition_number": None,
            "illustrator": None,
            "width": None,
            "height": None,
        }

@dataclass
class Magazine(Publication):
    edition_number: int = 1

    def __post_init__(self):
        self.type = "magazine"

    def to_record(self) -> Dict[str, Any]:
        return {
            "type": self.type,
            "title": self.title,
            "year": self.year,
            "readable": 1 if self.readable else 0,
            "author": None,
            "genre": None,
            "edition_number": self.edition_number,
            "illustrator": None,
            "width": None,
            "height": None,
        }

@dataclass
class Illustration(Publication):
    illustrator: str = ""
    width: float = 0.0
    height: float = 0.0

    def __post_init__(self):
        self.type = "illustration"

    def to_record(self) -> Dict[str, Any]:
        return {
            "type": self.type,
            "title": self.title,
            "year": self.year,
            "readable": 1 if self.readable else 0,
            "author": None,
            "genre": None,
            "edition_number": None,
            "illustrator": self.illustrator,
            "width": self.width,
            "height": self.height,
        }
