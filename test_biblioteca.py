"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
import pytest
from biblioteca import Libro, Biblioteca


@pytest.fixture
def biblioteca_poblada():
    """Fixture que crea una biblioteca con tres libros de prueba."""
    bib = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

    bib.agregar_libro(libro1)
    bib.agregar_libro(libro2)
    bib.agregar_libro(libro3)
    return bib


def test_buscar_titulo_existente(biblioteca_poblada):
    """Verifica que al buscar un título existente se devuelva el objeto Libro correcto."""
    encontrado = biblioteca_poblada.buscar_por_titulo("1984")

    assert encontrado is not None
    assert encontrado.titulo == "1984"
    assert encontrado.autor == "George Orwell"
    assert "Disponible" in encontrado.mostrar_info()


def test_rechazo_segundo_prestamo(biblioteca_poblada):
    """Verifica que un libro ya prestado no permita un segundo préstamo ni cambie su estado."""
    libro = biblioteca_poblada.buscar_por_titulo("Cien años de soledad")

    # Primer préstamo: debe cambiar a Prestado
    libro.prestar()
    assert "Prestado" in libro.mostrar_info()

    # Segundo intento de préstamo: debe mantenerse Prestado sin errores ni cambios
    resultado_segundo = libro.prestar()
    assert "Prestado" in libro.mostrar_info()
    # Si tu método prestar() devuelve False al rechazar, puedes descomentar la siguiente línea:
    # assert resultado_segundo is False


def test_libros_disponibles_tras_prestar_uno(biblioteca_poblada):
    """Verifica que la lista de libros disponibles disminuya tras prestar un ejemplar."""
    libro_a_prestar = biblioteca_poblada.buscar_por_titulo("El Principito")
    libro_a_prestar.prestar()

    # Filtramos los libros que siguen mostrando estado "Disponible"
    disponibles = [
        libro.titulo
        for libro in biblioteca_poblada.libros
        if "Disponible" in libro.mostrar_info()
    ]

    assert len(disponibles) == 2
    assert "El Principito" not in disponibles
    assert "1984" in disponibles
    assert "Cien años de soledad" in disponibles


def test_buscar_titulo_inexistente_y_devolucion(biblioteca_poblada):
    """Verifica el retorno de None para títulos inexistentes y el ciclo de devolución."""
    assert biblioteca_poblada.buscar_por_titulo("Don Quijote") is None

    libro = biblioteca_poblada.buscar_por_titulo("1984")
    libro.prestar()
    assert "Prestado" in libro.mostrar_info()

    libro.devolver()
    assert "Disponible" in libro.mostrar_info()