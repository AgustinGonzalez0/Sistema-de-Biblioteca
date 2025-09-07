# service.py
from typing import Optional, Dict, Any, List
from models import Book, Magazine, Illustration, Publication, PublicationType
import repository as repo

class ValidationError(Exception):
    pass

def _ensure_common(p: Publication):
    if not p.title or not p.title.strip():
        raise ValidationError("El título es obligatorio.")
    if p.year < 0:
        raise ValidationError("El año no puede ser negativo.")

def add_book(title: str, year: int, author: str, genre: str, readable: bool = True) -> int:
    book = Book(title=title, year=year, author=author, genre=genre, readable=readable)
    _ensure_common(book)
    return repo.create_publication(book.to_record())

def add_magazine(title: str, year: int, edition_number: int, readable: bool = True) -> int:
    if edition_number <= 0:
        raise ValidationError("El número de edición debe ser positivo.")
    magazine = Magazine(title=title, year=year, edition_number=edition_number, readable=readable)
    _ensure_common(magazine)
    return repo.create_publication(magazine.to_record())

def add_illustration(title: str, year: int, illustrator: str, width: float, height: float, readable: bool = True) -> int:
    if width <= 0 or height <= 0:
        raise ValidationError("Ancho y alto deben ser mayores a 0.")
    illustration = Illustration(
        title=title, year=year, illustrator=illustrator, width=width, height=height, readable=readable
    )
    _ensure_common(illustration)
    return repo.create_publication(illustration.to_record())

def get(pub_id: int) -> Optional[Dict[str, Any]]:
    return repo.get_publication(pub_id)

def list_all(p_type: Optional[PublicationType] = None) -> List[Dict[str, Any]]:
    return repo.list_publications(p_type)

def search(text: str):
    return repo.search_publications(text)

def update(pub_id: int, updates: Dict[str, Any]) -> bool:
    # Pequeño guardarraíl: no permitir cambiar 'type' por simplicidad
    updates = {k: v for k, v in updates.items() if k != "type"}
    return repo.update_publication(pub_id, updates)

def delete(pub_id: int) -> bool:
    return repo.delete_publication(pub_id)

def stats():
    return repo.stats_by_type()
