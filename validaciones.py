"""Modulo de validacion de entradas mediante expresiones regulares."""

import re
from excepciones import *

class Validaciones():
    """Agrupa los patrones regex y reglas de validacion de los datos de venta."""

    def __init__(self, ):
        pass

    def patron_num(self, ):
        """Devuelve la expresion regular para enteros positivos sin ceros a la izquierda."""
        patron_numero = r"^[1-9]\d*$"
        return patron_numero

    def patron_dec(self, ):
        """Devuelve la expresion regular para enteros y decimales positivos."""
        patron_decimal = r"^\d+(\.\d+)?$"
        return patron_decimal

    def patron_tex(self, ):
        """Devuelve la expresion regular para caracteres alfabeticos y espacios."""
        patron_texto = r"^[a-zA-Z\s]+$"
        return patron_texto

    def validar(self, numero_cliente, ancho, alto, material, precio_tela):
        """Valida formato y rango minimo de los datos de una venta"""

        if not re.match(self.patron_num(),numero_cliente):
            raise ErrorCliente("El numero de cliente debe ser un caracter valido.")
        if not re.match(self.patron_dec(),ancho):
            raise ErrorAncho("Ingrese una medida valida en el ancho.")
        if float(ancho) <= 0.30:
            raise ErrorAncho("El ancho debe ser mayor a 0.30 centimetros.")
        if not re.match(self.patron_dec(),alto):
            raise ErrorAlto("Ingrese una medida valida en el alto.")
        if float(alto) <= 0.30:
            raise ErrorAlto("El alto debe ser mayor a 0.30 centimetros.")
        if material == "Seleccionar material" :
            raise ErrorMaterial("Seleccione un material valido")
        if not re.match(self.patron_dec(),precio_tela):
            raise ErrorPrecio("Ingrese un precio por metro cuadrado valido.")
        if float(precio_tela) <= 0:
            raise ErrorPrecio("El precio debe ser mayor a cero.")