"""
El modulo Vista se encarga de construir y mostrar al usuario los widgets mediante los cuales va a ingresar los datos correspondientes para que el programa funcione.
"""

from tkinter import *
from tkinter import ttk
from tkinter.messagebox import *
from datetime import date
from excepciones import *
from controlador import Controlador


class Vista():
    """La clase Vista es la unica en este modulo y encapsula todos los metodos del modulo con sus respectivos atributos."""
    
    def __init__(self, root):
        """Esta clase instancia el objeto de la ventana root y conecta con el controlador en sus atributos, configura las medidas y el titulo de la ventana y ejecuta las funciones de crearwidgets(), actualizar_tabla_vista() y limpiar_entries() que estan declaradas debajo, para dejar todo listo para que el usuario tenga una buena experiencia."""
        self.root = root
        self.controlador = Controlador()
        self.root.title("Registro de ventas")
        self.root.columnconfigure(0, weight=0)
        self.root.columnconfigure(1, weight=0)
        self.crearwidgets()
        self.actualizar_tabla_vista()
        self.limpiar_entries()


    def crearwidgets(self, ):
        """crearwidgets() instancia los objetos correspondiendo el tipo de elemento que va a ser, y mediante GRID los ordena y imprime en la pantalla.
        Se encargan de generar los Labels, Entries, Separadores, Botones y el Treeview mediante el cual se va visualizar la informacion persistida en la base de datos."""
        
        descripcion = Label(self.root, text="Sistema de gestion de ventas de cortinas roller", font=("Arial",15,"bold"))
        descripcion.grid(row=1, column=0, columnspan=2, sticky=W, pady=(10, 0))
        
        fecha_hoy = date.today().strftime("%d/%m/%Y")
        
        fecha =  Label(self.root, text=(f"Hoy es: {fecha_hoy}"), font=("Arial", 12))
        fecha.grid(row=2, column=0, columnspan=1, sticky=W, pady=(0, 20))
        
        alta_label = Label(self.root, text="Alta de ventas:", font=("",15,"bold"),background="#56D662")
        alta_label.grid(row=3, column=0, sticky=W, pady=20)
        
        baja_label = Label(self.root, text="Baja de ventas:", font=("",15,"bold"),background="#D76B60")
        baja_label.grid(row=11, column=0, sticky=W, pady=20)
        
        mod_label = Label(self.root, text="Modificacion de ventas:", font=("",15,"bold"),background="#D6CC76")
        mod_label.grid(row=16, column=0, sticky=W, pady=20)
        
        
        
        nro_cliente = Label(self.root, text="Ingrese el numero de cliente:")
        nro_cliente.grid(row=4, column=0, sticky=W)
        
        ancho = Label(self.root, text="Ancho cortina: ")
        ancho.grid(row=5, column=0, sticky=W)
        
        alto = Label(self.root, text="Alto cortina: ")
        alto.grid(row=6, column=0, sticky=W)
        
        material = Label(self.root, text="Ingrese un material:")
        material.grid(row=7, column=0, sticky=W)
        
        precio_material = Label(self.root, text="Valor del mt2 material:")
        precio_material.grid(row=8, column=0, sticky=W)
        
        id_eliminar = Label(self.root, text="Ingrese el Nro de venta a eliminar:")
        id_eliminar.grid(row=12, column=0, sticky=W)
        
        label_mod = Label(self.root, text="Para modificar seleccione una venta de la lista y presione el boton Modificar.")
        label_mod.grid(row=17, column=0, sticky=W)
        
        #---------------------SEPARADORES
        
        separador = Label(self.root, text="")
        separador.grid(row=10, column=0, pady=10)
        
        separador2 = Label(self.root, text="")
        separador2.grid(row=2, column=0, pady=10)
        
        separador3 = Label(self.root, text="")
        separador3.grid(row=15, column=0, pady=10)
        
        #---------------------ENTRIES
        
        self.nro_cliente_entry_textva = StringVar()
        nro_cliente_entry = Entry(self.root, textvariable=self.nro_cliente_entry_textva)
        nro_cliente_entry.grid(row=4, column=1, sticky=W)
        
        self.ancho_entry_textva = StringVar()
        ancho_entry = Entry(self.root, textvariable=self.ancho_entry_textva)
        ancho_entry.grid(row=5, column=1, sticky=W)
        
        self.alto_entry_textva = StringVar()
        alto_entry = Entry(self.root, textvariable=self.alto_entry_textva)
        alto_entry.grid(row=6, column=1, sticky=W)
        
        self.opciones_material = ["BlackOut","SunScreen","Eclipse","Microperforado","Tela"]
        self.combo_material = ttk.Combobox(self.root, values=self.opciones_material, state="readonly", width=17)
        self.combo_material.grid(row=7, column=1, sticky=W)
        
        
        self.precio_material_entry_textva = StringVar()
        precio_material_entry = Entry(self.root, textvariable=self.precio_material_entry_textva)
        precio_material_entry.grid(row=8, column=1, sticky=W)
        
        self.id_eleminar_entry_textva = StringVar()
        id_eleminar_entry = Entry(self.root, textvariable=self.id_eleminar_entry_textva)
        id_eleminar_entry.grid(row=12, column=1, sticky=W)
        
        #----------------------------TREEVIEW
        
        columnas = ("venta_nro", "cliente_nro", "ancho", "alto", "mt2", "tela", "precio_tela", "precio_final", "fecha_venta")
        self.tv = ttk.Treeview(self.root, columns=columnas, show="headings")
        
        self.tv.heading("venta_nro", text="Numero de venta")
        self.tv.column("venta_nro",width=100)
        
        self.tv.heading("cliente_nro", text="Numero de cliente")
        self.tv.column("cliente_nro",width=110)
        
        self.tv.heading("ancho", text="Ancho cortina")
        self.tv.column("ancho",width=100)
        
        self.tv.heading("alto", text="Alto cortina")
        self.tv.column("alto",width=100)
        
        self.tv.heading("mt2", text="Metros cuadrados")
        self.tv.column("mt2",width=110)
        
        self.tv.heading("tela", text="Tela")
        self.tv.column("tela",width=100)
        
        self.tv.heading("precio_tela", text="Precio material")
        self.tv.column("precio_tela",width=110)
        
        self.tv.heading("precio_final", text="Precio final")
        self.tv.column("precio_final",width=100)
        
        self.tv.heading("fecha_venta", text="Fecha")
        self.tv.column("fecha_venta",width=100)
        
        self.tv.grid(row=3, rowspan=7, column=2,padx=50, pady=5)

#-----------BOTONES
        
        boton_confirmar = Button(self.root, text="Dar de alta", command=self.alta_venta_vista, bg="#56D662")
        boton_confirmar.grid(row=9, column=1, pady=15, sticky=N)
        
        boton_eliminar = Button(self.root, text="Eliminar venta", command=self.confirmacion_baja_vista, bg="#D76B60")
        boton_eliminar.grid(row=13, column=1, pady=15, sticky=N)
        
        boton_mod = Button(self.root, text="Modificar venta", command=self.abrir_ventana_mod_vista, bg="#D6CC76")
        boton_mod.grid(row=17, column=1, pady=15, sticky=N)


#--------FUNCIONES AUXILIARES 
    
    def alta_venta_vista(self, ):
        """Alta_Venta_Vista() es la rutina encargada de recibir los datos crudos de los usuarios mediante el metodo Get().
        Con los datos almacenados en variables se comunica con el modulo Controlador para pasarle los parametros para realizar el alta de los datos en la base de datos mediante Peewee."""
        
        try:
            numero_cliente = self.nro_cliente_entry_textva.get()
            ancho = self.ancho_entry_textva.get()
            alto = self.alto_entry_textva.get()
            mat = self.combo_material.get()
            precio = self.precio_material_entry_textva.get()
            
            self.controlador.alta_venta_controlador(numero_cliente, ancho, alto, mat, precio)
            
            showinfo("Venta añadida exitosamente", "Venta agregada al registro correctamente.")
            self.limpiar_entries()
            self.actualizar_tabla_vista()
        except CortinasError as e:
            showerror("Error en el ingreso de los datos", e)



    def confirmacion_baja_vista(self,):
        """Al igual que la rutina anterior de alta confirmacion_baja_vista() se comunica con Controlador con los parametros que la funcion validar_existencia_controlador().
        La cual ademas de verificar su validez mediante REGEX, valida su existencia en la base de datos y tiene excepciones personalizadas por si estos datos son invalidos.
        Si son validos, genera una ventana de confirmacion de seguridad y en caso de ser afirmativa,  se vuelve a comunicar con el Controlador para eliminar del registro la venta seleccionada."""
        
        try:
            venta_seleccionada = self.id_eleminar_entry_textva.get()
            self.controlador.validar_existencia_controlador(venta_seleccionada)
        except (ErrorSeleccionVenta,ErrorVentaInexistente) as e:
            showerror("Error en la seleccion de la venta", e)
        else: 
            confirmacion = askyesno("Confirmar baja",f"Esta seguro que quiere eliminar el registro de venta Nro {venta_seleccionada}")
            if confirmacion:
                self.controlador.baja_venta_controlador(venta_seleccionada)
                self.limpiar_entries()
                self.actualizar_tabla_vista()
                showinfo("Venta eliminada exitosamente", "Venta removida del registro correctamente.")
        finally:
            self.actualizar_tabla_vista()



    def abrir_ventana_mod_vista(self, ):
        """abrir_ventana_mod_vista() Es un metodo que se encarga de mediante TopLevel() de Tkinter, generar una nueva ventana emergente e imprimir los Labels, Entries y Botones que mostraran los datos la venta seleccionada.
        Mediante los botones en esta nueva ventana vamos a poder triggerear la funcion anidada confirmar_mod() para persistir los datos que fueron ingresados nuevamente o modificados."""
        
        seleccion = self.tv.selection()
        if not seleccion:
            showerror("Error", "Seleccione una venta de la lista para modificar. (Debe estar marcada en azul)")
        else:
            valores = self.tv.item(seleccion)["values"]
            ventana_mod = (Toplevel(self.root)) 
            
            c_mod = Label(ventana_mod, text="Cliente Nro:")
            c_mod.grid(row=0, column=0, sticky=W, padx=20)
            
            c_var = StringVar(value=valores[1])
            c_entry_mod = Entry(ventana_mod, textvariable=c_var)
            c_entry_mod.grid(row=0, column=1, padx=20)
            
            a_mod = Label(ventana_mod, text="Ancho:")
            a_mod.grid(row=1, column=0, sticky=W, padx=20)
            
            ancho_var = StringVar(value=valores[2])
            a_entry_mod = Entry(ventana_mod, textvariable=ancho_var)
            a_entry_mod.grid(row=1, column=1, padx=20)
            
            al_mod = Label(ventana_mod, text="Alto:")
            al_mod.grid(row=2, column=0, sticky=W, padx=20)
            
            alto_var = StringVar(value=valores[3])
            al_entry_mod = Entry(ventana_mod, textvariable=alto_var)
            al_entry_mod.grid(row=2, column=1, padx=20)
            
            m_mod = Label(ventana_mod, text="Material:")
            m_mod.grid(row=3, column=0, sticky=W, padx=20)
            
            combo_material_mod = ttk.Combobox(ventana_mod, values=self.opciones_material, state="readonly", width=17)
            combo_material_mod.set(valores[5])
            combo_material_mod.grid(row=3, column=1, sticky=W, padx=20)
                
            p_mod = Label(ventana_mod, text="Precio material:")
            p_mod.grid(row=4, column=0, sticky=W, padx=20)
                
            precio_var = StringVar(value=valores[6])
            p_entry_mod = Entry(ventana_mod, textvariable=precio_var)
            p_entry_mod.grid(row=4, column=1, padx=20)
            
            
            def confirmar_mod():
                """confirmar_mod() Es la rutina encargada de comunicarse con el Controlador para persistir los datos en la base de datos.
                Ademas tiene una excepcion en caso de que el usuario ingrese los datos de manera erronea."""
                
                try:
                    cliente = c_var.get()
                    ancho = ancho_var.get()
                    alto = alto_var.get()
                    material = combo_material_mod.get()
                    precio = precio_var.get()
                    id_venta = valores[0]
                    
                    self.controlador.guardar_mod_controlador(cliente, ancho, alto, material, precio, id_venta)
                    
                except (CortinasError) as e:
                    showerror("Error en la modificacion de los datos", e)
                    
                else:
                    ventana_mod.destroy()
                    showinfo("Cambios guardados", "La venta fue modificada correctamente.")
                finally: 
                    self.actualizar_tabla_vista()
                
                
            #botones dentro del else funcion abrir ventana mod vista 
            boton_mod = Button(ventana_mod, text="Guardar cambios", command= confirmar_mod, background="#56D662")
            boton_mod.grid(row=5, column=1, pady=10)
        
        
        
    def actualizar_tabla_vista(self, ):
        """Este es el metodo que se encarga de comunicarse con el controlador para finalmente mantener el TreeView aculizado con los datos cada vez que se ingresa, elimina o modifica un registro."""
        
        for x in self.tv.get_children():
            self.tv.delete(x)
        registros = self.controlador.actualizar_tabla_controlador()
        for x in registros:
            self.tv.insert("","end",values=x)
        
        
        
    def limpiar_entries(self, ):
        """El metodo limpiar_entries() se encarga de una vez que termina el ciclo de Tk, cada vez que se ingresa, elimina o modifica un registro, limpia las entradas para facilitar al usuario el ingreso de nuevos datos. """
        
        self.nro_cliente_entry_textva.set("")
        self.ancho_entry_textva.set("")
        self.alto_entry_textva.set("")
        self.precio_material_entry_textva.set("")
        self.id_eleminar_entry_textva.set("")
        self.combo_material.set("Seleccionar material")