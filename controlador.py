"""Modulo controlador que actúa como intermediario entre la vista y el modelo."""

from modelo import Modelo


class Controlador():

    def __init__(self, ):
        """Inicia el controlador instanciando el modelo de datos."""
        self.modelo = Modelo()


    def alta_venta_controlador(self, numero_cliente, ancho, alto, mat, precio):
        """Traslada al modelo el registro de una nueva venta.
        
        :param numero_cliente: Numero identificador del cliente.
        :type numero_cliente: str
        :param ancho: Ancho de la cortina en metros.
        :type ancho: str
        :param alto: Alto de la cortina en metros.
        :type alto: str
        :param mat: Nombre del material de la cortina seleccionado.
        :type mat: str
        :param precio: Precio por metro cuadrado del material.
        :type precio: str
        """
        
        self.modelo.alta_venta(numero_cliente, ancho, alto, mat, precio)


    def baja_venta_controlador(self, venta_seleccionada):
        """Se comunica con el modelo, pasandole los parametros necesarios para la eliminación de una venta existente.
        
        :param venta_seleccionada: Numero identificador de la venta a eliminar.
        :type venta_seleccionada: str
        """
        self.modelo.baja_venta(venta_seleccionada)


    def validar_existencia_controlador(self, venta_seleccionada):
        """Mediante el modelo , verifica si el numero de venta ingresado es valido y existe.
        
        :param venta_seleccionada: Numero identificador de la venta a consultar.
        :type venta_seleccionada: str
        :return: Valor del registro de venta encontrado en la base de datos.
        :rtype: conexion.Ventas
        """
        
        return self.modelo.validar_existencia(venta_seleccionada)


    def guardar_mod_controlador(self, cliente, ancho, alto, material, precio, id_venta):
        """Envia al modelo los datos actualizados para modificar una venta existente.
        
        :param cliente: numero identificador del cliente.
        :type cliente: str
        :param ancho: ancho de la cortina en metros.
        :type ancho: str
        :param alto: alto de la cortina en metros.
        :type alto: str
        :param material: tipo o nombre de la tela seleccionada.
        :type material: str
        :param precio: precio por metro cuadrado del material.
        :type precio: str
        :param id_venta: numero identificador de la venta a modificar.
        :type id_venta: int
        """

        return self.modelo.guardar_mod(cliente, ancho, alto, material, precio, id_venta)


    def actualizar_tabla_controlador(self, ):
        """Solicita al modelo el listado de todas las ventas registradas.

        :return: devuelve registros de la tabla Ventas en formato de tupla.
        """
        
        registros = self.modelo.actualizar_tabla()
        return registros