# repository.py
from typing import List, Optional, Dict, Any, Iterable, Tuple
from db import get_connection
from models import PublicationType

INSERT_SQL = """
INSERT INTO publications
(type, title, year, readable, author, genre, edition_number, illustrator, width, height)
VALUES (:type, :title, :year, :readable, :author, :genre, :edition_number, :illustrator, :width, :height)
"""

def create_publication(record: Dict[str, Any]) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(INSERT_SQL, record)
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id

def get_publication(pub_id: int) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM publications WHERE id = ?", (pub_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None

def list_publications(p_type: Optional[PublicationType] = None) -> List[Dict[str, Any]]:
    conn = get_connection()
    cur = conn.cursor()
    if p_type:
        cur.execute("SELECT * FROM publications WHERE type = ? ORDER BY title ASC", (p_type,))
    else:
        cur.execute("SELECT * FROM publications ORDER BY type, title ASC")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

def search_publications(text: str) -> List[Dict[str, Any]]:
    like = f"%{text}%"
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM publications
        WHERE title LIKE ? OR author LIKE ? OR genre LIKE ? OR illustrator LIKE ?
        ORDER BY title ASC
    """, (like, like, like, like))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

def update_publication(pub_id: int, updates: Dict[str, Any]) -> bool:
    if not updates:
        return False
    cols = ", ".join([f"{k} = :{k}" for k in updates.keys()])
    sql = f"UPDATE publications SET {cols} WHERE id = :id"
    params = updates.copy()
    params["id"] = pub_id
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql, params)
    conn.commit()
    changed = cur.rowcount > 0
    conn.close()
    return changed

def delete_publication(pub_id: int) -> bool:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM publications WHERE id = ?", (pub_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted

def stats_by_type() -> List[Tuple[str, int]]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT type, COUNT(*) as total
        FROM publications
        GROUP BY type
        ORDER BY total DESC
    """)
    rows = [(r["type"], r["total"]) for r in cur.fetchall()]
    conn.close()
    return rows
