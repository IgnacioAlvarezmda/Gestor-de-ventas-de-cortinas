"""Módulo de logica de negocio y persistencia de datos."""

import re
from validaciones import Validaciones
from excepciones import ErrorSeleccionVenta, ErrorVentaInexistente
from conexion import Ventas


class Modelo():
    """Gestiona las operaciones CRUD y cálculos de negocio sobre la tabla Ventas."""

    def __init__(self,):
        self.valid= Validaciones()

    def actualizar_tabla(self, ):
        """Obtiene todos los registros de ventas en formato de tuplas.

        :return: Colección de registros de Ventas convertidos a tuplas.
        :rtype: peewee.ModelTupleCursorWrapper
        """
        registros = Ventas.select().tuples() 
        #.tuples() convierte de obj a tupla para que Tv pueda leer
        return registros

    def alta_venta(self, cliente, ancho, alto, material, precio_tela):

        """Valida los datos, calcula precios y registra una nueva venta.

        :param cliente: numero identificador del cliente.
        :type cliente: str
        :param ancho: Ancho de la cortina en metros.
        :type ancho: str
        :param alto: Alto de la cortina en metros.
        :type alto: str
        :param material: Tipo de tela seleccionada.
        :type material: str
        :param precio_tela: Precio por metro cuadrado del material.
        :type precio_tela: str
        :raises CortinasError: Si algun campo no supera las validaciones.
        """
        self.valid.validar(cliente, ancho, alto, material, precio_tela)
        mt2 = float(ancho)*float(alto)
        precio_final = float(mt2)*float(precio_tela)
        
        tabla = Ventas()
        tabla.cliente_nro = int(cliente)
        tabla.ancho = float(ancho)
        tabla.alto = float(alto)
        tabla.mt2 = float(mt2)
        tabla.material = material
        tabla.precio = float(precio_tela)
        tabla.precio_final = float(precio_final)
        tabla.save() # = insert


    def baja_venta(self, venta):
        """Elimina de la base de datos la venta correspondiente al numero otorgado.

        :param venta: numero identificador de la venta a eliminar.
        :type venta: str
        """
        borrar = Ventas.get(Ventas.venta_nro == venta)
        borrar.delete_instance() 


    def validar_existencia(self, venta):
        """Valida el formato numerico de la pk y verifica que la venta exista en la base.

        :param venta: Numero identificador de la venta a consultar.
        :type venta: str
        :return: Instancia del registro de venta encontrado.
        :rtype: conexion.Ventas
        :raises ErrorSeleccionVenta: Si el valor ingresado no es un número entero valido.
        :raises ErrorVentaInexistente: Si no existe una venta con ese identificador.
        """
        if not re.match(self.valid.patron_num(), venta):
            raise ErrorSeleccionVenta("La venta ingresada debe ser un numero valido.")
        consulta = Ventas.get_or_none(Ventas.venta_nro == venta)
        #get_or_none, sino no dispara la excepcion ??
        
        if not consulta:
            raise ErrorVentaInexistente("La venta ingresada no corresponde a una venta existente.")
        else:
            return consulta


    def guardar_mod(self, cliente, ancho, alto, material, precio, id_venta):
        """Valida los datos actualizados, recalcula importes y modifica una venta existente."""
        
        self.valid.validar(cliente, ancho, alto, material, precio)
        
        mt2 = float(ancho) * float(alto)
        precio_final = mt2 * float(precio)

        actualizar = Ventas.update(
            cliente_nro = int(cliente),
            ancho = float(ancho),
            alto = float(alto),
            mt2 = float(mt2),
            material = material,
            precio = float(precio),
            precio_final = float(precio_final)
            ).where(Ventas.venta_nro == int(id_venta))
        actualizar.execute()