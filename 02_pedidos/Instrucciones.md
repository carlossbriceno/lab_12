# Ejercicio 2 — Dos clases y dos módulos
- `producto.py`: clase Producto; nombre y precio > 0; `mostrar_info()`.
- `pedido.py`: `from producto import Producto`; clase Pedido con cliente y lista `_productos`; `agregar_producto(producto)` valida `isinstance(producto, Producto)`, `calcular_total()` suma precios, `mostrar_resumen()` devuelve texto.
- `main.py`: crea 2 productos y 1 pedido; agrega, muestra total y resumen.
- `test_pedido.py`: al menos 3 tests (total de dos productos, pedido vacío, rechazo de tipo incorrecto).
**Decisión de diseño:** para un producto con precio no válido, usa `raise ValueError`. Para un elemento que no es Producto, usa `raise TypeError`.
