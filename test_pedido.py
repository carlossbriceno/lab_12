"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

import pytest
from producto import Producto
from pedido import Pedido


def test_total_dos_productos():
    """Verifica que el total sume correctamente el precio de dos productos."""
    pedido = Pedido("Carlos Pérez")
    p1 = Producto("Monitor 24\"", 180.00)
    p2 = Producto("Cable HDMI", 15.50)

    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    assert pedido.calcular_total() == pytest.approx(195.50)


def test_pedido_vacio():
    """Verifica el total y el resumen cuando no se han agregado productos."""
    pedido = Pedido("Ana Torres")

    assert pedido.calcular_total() == 0.0
    assert "sin productos" in pedido.mostrar_resumen()


def test_rechazo_tipo_incorrecto():
    """Verifica que agregar un elemento que no es Producto lance TypeError."""
    pedido = Pedido("Luis Rojas")

    with pytest.raises(TypeError):
        pedido.agregar_producto("Laptop")

    with pytest.raises(TypeError):
        pedido.agregar_producto({"nombre": "Laptop", "precio": 900})


def test_precio_producto_invalido():
    """Verifica la decisión de diseño: precio <= 0 lanza ValueError."""
    with pytest.raises(ValueError):
        Producto("Cuaderno", 0)

    with pytest.raises(ValueError):
        Producto("Bolígrafo", -5.0)