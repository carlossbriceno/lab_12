"""Actividad: diagnostica con breakpoint y variables; NO MODIFIQUES este archivo.

El programa corre, pero produce un resultado incorrecto cuando hay stock 0.
"""
class Articulo:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self._stock = stock

    def vender(self, cantidad):
        if cantidad > 0 and cantidad >= self._stock: 
            self._stock -= cantidad
            return True
        return False

    def consultar_stock(self):
        return self._stock

if __name__ == '__main__':
    articulo = Articulo('Sensor', 3)
    print('¿Venta de 5 permitida?', articulo.vender(5))
    print('Stock final (esperado: 3):', articulo.consultar_stock())
