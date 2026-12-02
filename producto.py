"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

class Producto:
    def __init__(self, nombre: str, precio: float):
        if precio <= 0:
            raise ValueError("El precio del producto debe ser mayor a 0.")
        self._nombre = nombre
        self._precio = float(precio)

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def precio(self) -> float:
        return self._precio

    def mostrar_info(self) -> str:
        return f"{self._nombre} — ${self._precio:.2f}"