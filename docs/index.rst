.. programa_cortinas documentation master file, created by
   sphinx-quickstart on Thu Nov 26 03:29:27 2026.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Documentacion del Gestor de Ventas
==================================

**Gestor de Ventas** es una aplicacion de escritorio escrita en Python para la administración de ventas de cortinas roller a medida.
Permite registrar pedidos, calcular automáticamente superficies en metros cuadrados e importes finales según el tipo de material, consultar y modificar o dar de baja ventas almacenadas que se registran con todos los detalles necesarios.

Arquitectura y Tecnologia
-------------------------

El programa está estructurado bajo el patrón **Modelo-Vista-Controlador (MVC)** y **Programacion Orientada a Objetos(POO)** .
Utiliza las siguientes herramientas:

* **Interfaz Gráfica:** ``Tkinter`` y ``ttk.Treeview`` para la gestión visual y tabulación de registros.
* **Persistencia de Datos:** ``SQLite`` administrado mediante el ORM ``Peewee``.


* **vista:** Construye la interfaz gráfica de usuario mediante ``Tkinter`` y ``ttk.Treeview``, capturando los datos ingresados en el formulario y mostrando el listado actualizado de ventas.
* **controlador:** Actúa como intermediario entre la interfaz y la lógica de negocio, gestionando los eventos de los botones (alta, baja y modificación), coordinando las llamadas al modelo y comunicando los resultados o alertas al usuario.
* **modelo:** Implementa las operaciones CRUD, calcula automáticamente la superficie en metros cuadrados y el importe total según el precio de la tela, y ejecuta las consultas sobre la base de datos.
* **conexion:** Configura la conexión con la base de datos ``SQLite`` y define la estructura de la tabla ``Ventas`` utilizando el ORM ``Peewee``.
* **validaciones:** Verifica mediante expresiones regulares (``re``) que los datos numéricos y textuales cumplan con el formato esperado antes de ser procesados.
* **excepciones:** Define una jerarquía de excepciones personalizadas para capturar y reportar errores específicos de carga, selección o registros inexistentes.

Flujo de Funcionamiento
-----------------------

Al iniciar la aplicación desde el punto de entrada principal, el **controlador** instancia la **vista** y solicita al **modelo** los registros almacenados en ``SQLite`` para poblar la tabla inicial. Cada vez que el usuario ejecuta una acción desde la interfaz, el controlador delega la solicitud al modelo, el cual valida los campos a través de **validaciones** (disparando las **excepciones** correspondientes ante cualquier inconsistencia), realiza los cálculos y actualiza la persistencia mediante **conexion**, reflejando inmediatamente los cambios en pantalla.

https://github.com/IgnacioAlvarezmda.

Indice
------


.. toctree::
   conexion
   controlador
   excepciones
   modelo
   validaciones
   vista
