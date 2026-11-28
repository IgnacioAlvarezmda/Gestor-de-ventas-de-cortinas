"""Modulo de conexion a la base de datos SQLite y definicion de ORM."""

from peewee import *
import datetime
from excepciones import *

db = SqliteDatabase("cortinasdb.db")

class BaseModel(Model):
    """Modelo base de Peewee que vincula las tablas con la base de datos SQLite."""
    class Meta:
        database = db

#tabla
class Ventas(BaseModel):
    """Representa la tabla de ventas de cortinas roller en la base de datos.
    
    :cvar venta_nro: Clave primaria autoincremental de la venta.
    :cvar cliente_nro: Número identificador del cliente.
    :cvar ancho: Ancho de la cortina en metros.
    :cvar alto: Alto de la cortina en metros.
    :cvar mt2: Superficie total calculada en metros cuadrados.
    :cvar material: Nombre o tipo de tela de la cortina.
    :cvar precio: Precio por metro cuadrado del material.
    :cvar precio_final: Importe total de la operación.
    :cvar fecha_venta: Fecha de registro de la venta (sin hora).
    """

    venta_nro = AutoField()#PK
    cliente_nro = IntegerField()
    ancho = FloatField()
    alto = FloatField()
    mt2 = FloatField()
    material = CharField(max_length=20)
    precio = FloatField()
    precio_final = FloatField()
    fecha_venta = DateField(default=datetime.date.today) # guardar sin la hora ?

try:
    db.connect()
    db.create_tables([Ventas])

except DatabaseError as e:
    raise ErrorCreacionDataBase (f"Hubo un error al intentar crear/conectarse con la base de datos: {e}")

finally:
    pass

