"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""
class Libro:
    def __init__(self, titulo: str, autor: str, anio: int):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self) -> bool:
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self) -> None:
        self._disponible = True

    def mostrar_info(self) -> str:
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro: Libro) -> None:
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo: str):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None


if __name__ == "__main__":
    # a. Crear una Biblioteca y tres objetos Libro diferentes
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

    # b. Agregar los tres libros al catálogo
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    # c. Buscar un libro por su título, verificar que fue encontrado y mostrar su información
    print("--- Búsqueda inicial ---")
    libro_encontrado = biblioteca.buscar_por_titulo("1984")
    if libro_encontrado is not None:
        print("Libro encontrado:", libro_encontrado.mostrar_info())
    else:
        print("Libro no encontrado.")

    # d. Prestarlo, mostrar nuevamente la información y comprobar que cambió a «Prestado»
    print("\n--- Primer préstamo ---")
    libro_encontrado.prestar()
    print(libro_encontrado.mostrar_info())

    # e. Intentar prestarlo otra vez: no debe producirse un segundo préstamo
    print("\n--- Intento de segundo préstamo ---")
    exito_segundo_prestamo = libro_encontrado.prestar()
    print("¿Se pudo prestar de nuevo?:", exito_segundo_prestamo)
    print(libro_encontrado.mostrar_info())

    # f. Devolverlo y comprobar que su estado es «Disponible»
    print("\n--- Devolución ---")
    libro_encontrado.devolver()
    print(libro_encontrado.mostrar_info())

    # g. Buscar un título inexistente y comprobar que se obtiene None
    print("\n--- Búsqueda de libro inexistente ---")
    busqueda_nula = biblioteca.buscar_por_titulo("Don Quijote de la Mancha")
    print("Resultado de búsqueda inexistente:", busqueda_nula)