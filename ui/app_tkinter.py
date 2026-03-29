import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Campo de entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Evento ENTER
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Lista de tareas
        self.listbox = tk.Listbox(root, width=50)
        self.listbox.pack(pady=10)

        # Evento doble clic
        self.listbox.bind("<Double-1>", self.completar_tarea_evento)

        # Botones
        tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea).pack()
        tk.Button(root, text="Marcar Completada", command=self.completar_tarea).pack()
        tk.Button(root, text="Eliminar", command=self.eliminar_tarea).pack()

    def actualizar_lista(self):
        self.listbox.delete(0, tk.END)
        for tarea in self.servicio.listar_tareas():
            texto = tarea.descripcion
            if tarea.completada:
                texto = "[Hecho] " + texto
            self.listbox.insert(tk.END, f"{tarea.id}. {texto}")

    def agregar_tarea(self):
        descripcion = self.entry.get()
        if descripcion:
            self.servicio.agregar_tarea(descripcion)
            self.entry.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Ingrese una tarea")

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def obtener_id_seleccionado(self):
        try:
            seleccion = self.listbox.get(self.listbox.curselection())
            return int(seleccion.split(".")[0])
        except:
            return None

    def completar_tarea(self):
        id_tarea = self.obtener_id_seleccionado()
        if id_tarea:
            self.servicio.completar_tarea(id_tarea)
            self.actualizar_lista()

    def completar_tarea_evento(self, event):
        self.completar_tarea()

    def eliminar_tarea(self):
        id_tarea = self.obtener_id_seleccionado()
        if id_tarea:
            self.servicio.eliminar_tarea(id_tarea)
            self.actualizar_lista()
            