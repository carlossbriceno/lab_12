# Programación I · Laboratorio semana 12 · POO, debugging y pytest

**Trabajo individual**

Nombre y apellido: 

## Objetivo
Ampliar el sistema de biblioteca realizado en el prelaboratorio, implementar una segunda relación entre clases en archivos separados, depurar fallos y crear pruebas automatizadas con pytest.

## Estructura y consignas
- `01_biblioteca/`: copia aquí tu archivo **propio** `biblioteca.py` entregado en el prelaboratorio. Extiende `Biblioteca` con `listar_disponibles()` (devuelve objetos `Libro`) y `prestar_por_titulo(titulo)` (busca y solicita préstamo; devuelve `False` si no existe o ya está prestado). Agrega al menos 3 pruebas en `test_biblioteca.py`. Conserva el comportamiento original.
- `02_pedidos/`: programa desde cero `Producto` (nombre, precio validado >0, `mostrar_info`) y `Pedido` (cliente, lista privada `_productos`, `agregar_producto`, `calcular_total`, `mostrar_resumen`). **`Producto` debe vivir en `producto.py`; `Pedido` en `pedido.py` e importar `Producto`**. Ejecuta `main.py` con dos productos y escribe al menos 3 pruebas en `test_pedido.py`.
- `03_debugging/`: ejecuta `inventario_con_error.py`; localiza el error usando breakpoints en VS Code, explica la causa en `reflexiones/respuestas.md` y crea `inventario_corregido.py` con tu versión corregida. No edites el original.
- `analisis/respuestas.md`: responde qué inspeccionaste en el depurador, qué falló y cómo lo corregiste, y qué demostró pytest.

## Reglas
- Código desarrollado individualmente; no se entregan clases ni métodos preescritos para completar.
- El prelaboratorio es el punto de partida del **primer ejercicio**. 
- Debes probar casos válidos e inválidos. Puedes utilizar `assert` y `pytest.raises` según el comportamiento que decidas implementar.
- Si usas `__init__.py` no es necesario; ejecuta pytest **desde cada carpeta** para evitar problemas de imports.

## Preparación (una sola vez)
```bash
python -m venv .venv
# Activa el entorno según tu sistema operativo
python -m pip install pytest
```
Desde la carpeta de cada ejercicio:
```bash
python -m pytest -v
```

## GitHub · entrega
1. Crea tu repositorio individual a partir de la plantilla publicada por el docente, o incorpora estas carpetas a tu repositorio individual según indique el profesor.
2. Completa tus datos en este README, invita al profesor como colaborador y conserva **el mismo nombre de carpetas**.
3. Realiza commits por avance real: `feat: ampliar biblioteca`, `test: agregar pruebas biblioteca`, `feat: implementar producto y pedido`, `fix: corregir inventario`, `docs: reflexionar sobre debugging`.
4. Sube el trabajo y entrega el enlace a tu repositorio. **No incluyas `.venv`, `__pycache__` ni credenciales.**

## Criterios de verificación
- Biblioteca extendida y funcional; préstamos inválidos no alteran estados.
- Producto y Pedido separados con importación correcta, validación y suma de precios.
- Uso real del depurador, error corregido y explicación escrita.
- Pruebas ejecutadas, casos válidos/inválidos y commits visibles.
