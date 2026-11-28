# Gestor de Ventas

Aplicación de escritorio en Python para administrar la venta de **cortinas roller a medida**.

Permite registrar pedidos, calcular automáticamente los metros cuadrados y el importe final según el material, y consultar, modificar o dar de baja las ventas guardadas.

## Características

- Alta, baja, modificación y consulta de ventas (CRUD).
- Cálculo automático de la superficie (m²) y del importe total según el precio de la tela.
- Validación de los datos ingresados con expresiones regulares.
- Manejo de errores con excepciones personalizadas.
- Listado de ventas en una tabla dentro de la interfaz.

## Tecnologías

- **Python 3**
- **Tkinter** y `ttk.Treeview` para la interfaz gráfica
- **SQLite** como base de datos
- **Peewee** como ORM

## Arquitectura

El proyecto sigue el patrón **Modelo-Vista-Controlador (MVC)** y programación orientada a objetos.

| Módulo | Responsabilidad |
|---|---|
| `vista` | Interfaz gráfica: formulario de carga y tabla de ventas |
| `controlador` | Intermediario entre la interfaz y el modelo; maneja los eventos de los botones |
| `modelo` | Operaciones CRUD y cálculo de m² e importes |
| `conexion` | Conexión a SQLite y definición de la tabla `Ventas` con Peewee |
| `validaciones` | Verificación de formato de los datos con `re` |
| `excepciones` | Excepciones personalizadas para errores de carga, selección y registros inexistentes |

## Instalación

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/IgnacioAlvarezmda/Gestor-de-ventas-de-cortinas.git
   cd Gestor-de-ventas-de-cortinas
   ```

2. (Opcional) Crear y activar un entorno virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate      # En Windows: venv\Scripts\activate
   ```

3. Instalar las dependencias:

   ```bash
   pip install peewee
   ```

   Tkinter y SQLite vienen incluidos con Python. En algunas distribuciones de Linux hay que instalar Tkinter aparte (por ejemplo, `sudo apt install python3-tk`).

## Uso

Ejecutar el programa desde la carpeta del proyecto:

```bash
python __main__.py
```

También se puede abrir `__main__.py` en un editor como VS Code y ejecutarlo con el botón de *Run*.

Al iniciar, la aplicación crea la base de datos si no existe y muestra las ventas guardadas en la tabla principal. Desde el formulario se pueden cargar nuevas ventas, y seleccionando una fila de la tabla se puede modificar o dar de baja.

## Datos de cada venta

Cada registro de la tabla `Ventas` guarda: número de venta, número de cliente, fecha de venta, alto, ancho, metros cuadrados, material, precio por m² y precio final.

## Documentación

La documentación completa de cada módulo, clase y método está generada con **Sphinx**.

Para generarla en tu computadora:

```bash
cd docs
make html
```

El resultado queda en `docs/_build/html/index.html`.

## Autor

**Ignacio Alvarez**
GitHub: [IgnacioAlvarezmda](https://github.com/IgnacioAlvarezmda)
