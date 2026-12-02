"""Crea aquí una versión propia corregida después de depurar con VS Code."""

class Articulo:
    def __init__(self, nombre: str, stock: int):
        if stock < 0:
            raise ValueError("El stock inicial no puede ser negativo.")
        self.nombre = nombre
        self._stock = stock

    def vender(self, cantidad: int) -> bool:
        if cantidad > 0 and cantidad <= self._stock:
            self._stock -= cantidad
            return True
        return False

    def consultar_stock(self) -> int:
        return self._stock


if __name__ == "__main__":
    sin_stock = Articulo("Sensor", 0)
    print("¿Venta de 1 con stock 0?", sin_stock.vender(1))
    print("Stock con 0 (esperado: 0):", sin_stock.consultar_stock())

    articulo = Articulo("Sensor", 3)
    print("¿Venta de 5 permitida?", articulo.vender(5))
    print("Stock final (esperado: 3):", articulo.consultar_stock())

    print("¿Venta de 3 permitida?", articulo.vender(3))
    print("Stock tras vender todo (esperado: 0):", articulo.consultar_stock())