import sqlite3

def conectar():
    """Conecta a la base de datos y crea la tabla si no existe."""
    conn = sqlite3.connect("biblioteca.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            genero TEXT NOT NULL,
            leido TEXT NOT NULL CHECK(leido IN ('si', 'no'))
        );
    """)
    conn.commit()
    return conn


def agregar_libro(conn):
    titulo = input("Título del libro: ")
    autor = input("Autor: ")
    genero = input("Género: ")
    leido = input("¿Leído? (si/no): ").lower()

    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO libros (titulo, autor, genero, leido) VALUES (?, ?, ?, ?)",
        (titulo, autor, genero, leido)
    )
    conn.commit()
    print("\n✔ Libro agregado con éxito.\n")


def actualizar_libro(conn):
    ver_libros(conn)
    id_libro = input("ID del libro a actualizar: ")

    titulo = input("Nuevo título: ")
    autor = input("Nuevo autor: ")
    genero = input("Nuevo género: ")
    leido = input("¿Leído? (si/no): ").lower()

    cursor = conn.cursor()
    cursor.execute("""
        UPDATE libros 
        SET titulo = ?, autor = ?, genero = ?, leido = ? 
        WHERE id = ?
    """, (titulo, autor, genero, leido, id_libro))
    conn.commit()
    print("\n✔ Libro actualizado correctamente.\n")


def eliminar_libro(conn):
    ver_libros(conn)
    id_libro = input("ID del libro a eliminar: ")

    cursor = conn.cursor()
    cursor.execute("DELETE FROM libros WHERE id = ?", (id_libro,))
    conn.commit()
    print("\n✔ Libro eliminado.\n")


def ver_libros(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()

    print("\n LISTADO DE LIBROS")
    print("-" * 40)
    for libro in libros:
        print(f"ID: {libro[0]}")
        print(f"Título: {libro[1]}")
        print(f"Autor: {libro[2]}")
        print(f"Género: {libro[3]}")
        print(f"Leído: {libro[4]}")
        print("-" * 40)
    print()


def buscar_libros(conn):
    print("\nBuscar por:")
    print("1. Título")
    print("2. Autor")
    print("3. Género")
    opcion = input("Elige una opción: ")

    campo = ""
    if opcion == "1":
        campo = "titulo"
    elif opcion == "2":
        campo = "autor"
    elif opcion == "3":
        campo = "genero"
    else:
        print(" Opción no válida.\n")
        return

    valor = input(f"Introduce {campo}: ")

    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM libros WHERE {campo} LIKE ?", ('%' + valor + '%',))
    resultados = cursor.fetchall()

    print("\n RESULTADOS DE BÚSQUEDA")
    print("-" * 40)
    for libro in resultados:
        print(f"ID: {libro[0]}")
        print(f"Título: {libro[1]}")
        print(f"Autor: {libro[2]}")
        print(f"Género: {libro[3]}")
        print(f"Leído: {libro[4]}")
        print("-" * 40)
    print()


def menu():
    conn = conectar()

    while True:
        print(" MENÚ BIBLIOTECA PERSONAL")
        print("1. Agregar libro")
        print("2. Actualizar libro")
        print("3. Eliminar libro")
        print("4. Ver libros")
        print("5. Buscar libros")
        print("6. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            agregar_libro(conn)
        elif opcion == "2":
            actualizar_libro(conn)
        elif opcion == "3":
            eliminar_libro(conn)
        elif opcion == "4":
            ver_libros(conn)
        elif opcion == "5":
            buscar_libros(conn)
        elif opcion == "6":
            print("\n Saliendo del programa...")
            conn.close()
            break
        else:
            print("\n Opción inválida. Intenta de nuevo.\n")


if __name__ == "__main__":
    menu()
