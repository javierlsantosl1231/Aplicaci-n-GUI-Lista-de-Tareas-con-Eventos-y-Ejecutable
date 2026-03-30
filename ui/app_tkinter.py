import tkinter as tk
from servicios.tarea_servicio import TareaServicio

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        frame = tk.Frame(root)
        frame.pack()

        tk.Button(frame, text="Añadir", command=self.agregar_tarea).pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Completar", command=self.completar_tarea).pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Eliminar", command=self.eliminar_tarea).pack(side=tk.LEFT, padx=5)

        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)
        self.lista.bind("<Double-1>", self.completar_tarea_evento)

        self.actualizar_lista()

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def completar_tarea_evento(self, event):
        self.completar_tarea()

    def agregar_tarea(self):
        desc = self.entry.get()
        if desc:
            self.servicio.agregar_tarea(desc)
            self.entry.delete(0, tk.END)
            self.actualizar_lista()

    def completar_tarea(self):
        sel = self.lista.curselection()
        if sel:
            tarea = self.servicio.obtener_tareas()[sel[0]]
            self.servicio.completar_tarea(tarea.id)
            self.actualizar_lista()

    def eliminar_tarea(self):
        sel = self.lista.curselection()
        if sel:
            tarea = self.servicio.obtener_tareas()[sel[0]]
            self.servicio.eliminar_tarea(tarea.id)
            self.actualizar_lista()

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for t in self.servicio.obtener_tareas():
            texto = t.descripcion
            if t.completado:
                texto = "[Hecho] " + texto
            self.lista.insert(tk.END, texto)
