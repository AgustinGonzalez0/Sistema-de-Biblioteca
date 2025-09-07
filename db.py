# db.py
import sqlite3
from pathlib import Path

DB_PATH = Path("library.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def migrate():
    conn = get_connection()
    cur = conn.cursor()

    # Tabla principal: una sola tabla con columnas específicas por tipo
    cur.execute("""
    CREATE TABLE IF NOT EXISTS publications (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        type            TEXT NOT NULL CHECK(type IN ('book','magazine','illustration')),
        title           TEXT NOT NULL,
        year            INTEGER NOT NULL CHECK(year >= 0),
        readable        INTEGER NOT NULL DEFAULT 1 CHECK(readable IN (0,1)),

        -- Campos de libro
        author          TEXT,
        genre           TEXT,

        -- Campos de revista
        edition_number  INTEGER,

        -- Campos de ilustración
        illustrator     TEXT,
        width           REAL CHECK(width IS NULL OR width > 0),
        height          REAL CHECK(height IS NULL OR height > 0),

        created_at      TEXT NOT NULL DEFAULT (datetime('now')),
        updated_at      TEXT NOT NULL DEFAULT (datetime('now'))
    );
    """)

    # Trigger para updated_at
    cur.execute("""
    CREATE TRIGGER IF NOT EXISTS trg_publications_updated_at
    AFTER UPDATE ON publications
    FOR EACH ROW
    BEGIN
        UPDATE publications
        SET updated_at = datetime('now')
        WHERE id = NEW.id;
    END;
    """)

    # Índices útiles
    cur.execute("CREATE INDEX IF NOT EXISTS idx_publications_type ON publications(type);")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_publications_title ON publications(title);")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_publications_year ON publications(year);")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    migrate()
    print("Migración completada. Base de datos lista en", DB_PATH.resolve())
