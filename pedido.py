"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto


class Pedido:
    def __init__(self, cliente: str):
        self._cliente = cliente
        self._productos = []

    @property
    def cliente(self) -> str:
        return self._cliente

    def agregar_producto(self, producto: Producto) -> None:
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")
        self._productos.append(producto)

    def calcular_total(self) -> float:
        return sum(p.precio for p in self._productos)

    def mostrar_resumen(self) -> str:
        if not self._productos:
            return f"Pedido de {self._cliente}: sin productos (Total: $0.00)"

        detalle = "\n".join(f"  - {p.mostrar_info()}" for p in self._productos)
        return (
            f"Pedido de {self._cliente}:\n"
            f"{detalle}\n"
            f"Total: ${self.calcular_total():.2f}"
        )