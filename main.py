"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto
from pedido import Pedido


def main():
    prod1 = Producto("Teclado mecánico", 85.50)
    prod2 = Producto("Mouse inalámbrico", 34.50)

    pedido = Pedido("María Gómez")
    pedido.agregar_producto(prod1)
    pedido.agregar_producto(prod2)

    print(f"Total calculado: ${pedido.calcular_total():.2f}")
    print("-" * 35)
    print(pedido.mostrar_resumen())


if __name__ == "__main__":
    main()