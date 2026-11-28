"""Este modulo define la jerarquia de excepciones personalizadas del programa."""

#clase padre
class CortinasError(Exception):
    """Excepcion padre de la que heredan todos los errores personalizados del sistema."""
    pass

#ERRORES DE MEDIDAS----------------
class ErrorMedidas(CortinasError):
    pass

class ErrorAncho(ErrorMedidas):
    pass
class ErrorAlto(ErrorMedidas):
    pass

#ERRORES DE CLIENTES----------------
class ErrorCliente(CortinasError):
    pass


#ERRORES DE SELECCION----------------
class ErrorMaterial(CortinasError):
    pass
class ErrorSeleccionVenta(CortinasError):
    pass

#ERRORES DE PRECIO----------------
class ErrorPrecio(CortinasError):
    pass

#ERRORES DE BASE DE DATOS-----------

class ErrorVentaInexistente(CortinasError):
    pass

class ErrorDB(CortinasError):
    pass

class ErrorCreacionDataBase(CortinasError):
    pass