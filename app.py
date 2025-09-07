# app.py
from db import migrate
import service as svc

def print_row(r):
    print(f"[{r['id']}] {r['type'].upper()} | {r['title']} ({r['year']}) | readable={bool(r['readable'])}")
    if r['type'] == 'book':
        print(f"    Autor: {r.get('author') or '-'} | Género: {r.get('genre') or '-'}")
    elif r['type'] == 'magazine':
        print(f"    Edición: {r.get('edition_number')}")
    elif r['type'] == 'illustration':
        print(f"    Ilustrador: {r.get('illustrator') or '-'} | {r.get('width')}x{r.get('height')}")

def seed_demo():
    try:
        svc.add_book("El Hobbit", 1937, "J.R.R. Tolkien", "Fantasía")
        svc.add_book("Cien años de soledad", 1967, "G. García Márquez", "Realismo mágico")
        svc.add_magazine("National Geographic - Marte", 2021, 348)
        svc.add_illustration("Bosque Nocturno", 2023, "A. Ruiz", 29.7, 21.0)
    except Exception:
        # Ignorar si ya fueron cargados
        pass

def menu():
    print("\n=== Biblioteca (SQLite) ===")
    print("1) Listar todo")
    print("2) Listar por tipo (book/magazine/illustration)")
    print("3) Buscar por texto")
    print("4) Agregar libro")
    print("5) Agregar revista")
    print("6) Agregar ilustración")
    print("7) Ver detalle por ID")
    print("8) Actualizar por ID (título/año/otros)")
    print("9) Eliminar por ID")
    print("10) Stats por tipo")
    print("0) Salir")

def main():
    migrate()
    seed_demo()

    while True:
        menu()
        op = input("Opción: ").strip()
        if op == "0":
            break
        try:
            if op == "1":
                for r in svc.list_all():
                    print_row(r)
            elif op == "2":
                t = input("Tipo (book/magazine/illustration): ").strip().lower()
                for r in svc.list_all(t if t in ("book","magazine","illustration") else None):
                    print_row(r)
            elif op == "3":
                q = input("Texto a buscar: ").strip()
                res = svc.search(q)
                if not res: print("Sin resultados.")
                for r in res: print_row(r)
            elif op == "4":
                title = input("Título: ")
                year = int(input("Año: "))
                author = input("Autor: ")
                genre = input("Género: ")
                new_id = svc.add_book(title, year, author, genre)
                print("Libro agregado con ID", new_id)
            elif op == "5":
                title = input("Título: ")
                year = int(input("Año: "))
                edition = int(input("Número de edición: "))
                new_id = svc.add_magazine(title, year, edition)
                print("Revista agregada con ID", new_id)
            elif op == "6":
                title = input("Título: ")
                year = int(input("Año: "))
                illustrator = input("Ilustrador: ")
                width = float(input("Ancho (cm): "))
                height = float(input("Alto (cm): "))
                new_id = svc.add_illustration(title, year, illustrator, width, height)
                print("Ilustración agregada con ID", new_id)
            elif op == "7":
                pid = int(input("ID: "))
                r = svc.get(pid)
                if not r: print("No encontrado.")
                else: print_row(r)
            elif op == "8":
                pid = int(input("ID: "))
                print("Dejar vacío para no cambiar.")
                title = input("Nuevo título: ").strip()
                year = input("Nuevo año: ").strip()
                readable = input("¿Legible? (s/n): ").strip().lower()
                updates = {}
                if title: updates["title"] = title
                if year: updates["year"] = int(year)
                if readable in ("s","n"):
                    updates["readable"] = 1 if readable == "s" else 0

                # Campos opcionales según tipo
                r = svc.get(pid)
                if not r:
                    print("No encontrado.")
                else:
                    if r["type"] == "book":
                        author = input("Autor: ").strip()
                        genre = input("Género: ").strip()
                        if author: updates["author"] = author
                        if genre: updates["genre"] = genre
                    elif r["type"] == "magazine":
                        edition = input("Número de edición: ").strip()
                        if edition: updates["edition_number"] = int(edition)
                    elif r["type"] == "illustration":
                        illustrator = input("Ilustrador: ").strip()
                        width = input("Ancho (cm): ").strip()
                        height = input("Alto (cm): ").strip()
                        if illustrator: updates["illustrator"] = illustrator
                        if width: updates["width"] = float(width)
                        if height: updates["height"] = float(height)

                    ok = svc.update(pid, updates)
                    print("Actualizado." if ok else "Sin cambios.")
            elif op == "9":
                pid = int(input("ID: "))
                ok = svc.delete(pid)
                print("Eliminado." if ok else "No encontrado.")
            elif op == "10":
                for t, n in svc.stats():
                    print(f"{t}: {n}")
            else:
                print("Opción inválida.")
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
