# Ejercicio 1 — Continuación del prelaboratorio
**Copia tu `biblioteca.py` original** aquí. Mantén `Libro` (titulo, autor, anio, _disponible, prestar, devolver, mostrar_info) y `Biblioteca` (libros, agregar_libro, buscar_por_titulo).
Agrega `listar_disponibles()` y `prestar_por_titulo(titulo)`. El segundo debe devolver False si el libro no existe o no está disponible. Escribe tres tests que cubran: libro encontrado, préstamo válido, repetido o inexistente.

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self):
        return [libro for libro in self.libros if libro._disponible]

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        return libro.prestar()

#test de verificasion

if __name__ == "__main__":
    # Configuración inicial del catálogo
    biblio = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)
    biblio.agregar_libro(libro3)

    # Test 1: Libro encontrado
    encontrado = biblio.buscar_por_titulo("1984")
    assert encontrado is not None, "Error: El libro '1984' debería haberse encontrado."
    assert encontrado.titulo == "1984"
    print("Test 1 (Libro encontrado): PASÓ ->", encontrado.mostrar_info())

    # Test 2: Préstamo válido
    prestamo_valido = biblio.prestar_por_titulo("1984")
    assert prestamo_valido is True, "Error: El préstamo de '1984' debería ser válido."
    assert len(biblio.listar_disponibles()) == 2, "Error: Deberían quedar 2 libros disponibles."
    print("Test 2 (Préstamo válido): PASÓ ->", encontrado.mostrar_info())

    # Test 3: Préstamo repetido o libro inexistente
    prestamo_repetido = biblio.prestar_por_titulo("1984")
    assert prestamo_repetido is False, "Error: No debería permitirse prestar un libro ya prestado."

    prestamo_inexistente = biblio.prestar_por_titulo("Don Quijote")
    assert prestamo_inexistente is False, "Error: No debería permitirse prestar un libro inexistente."
    print("Test 3 (Préstamo repetido o inexistente): PASÓ -> Ambos devolvieron False.")