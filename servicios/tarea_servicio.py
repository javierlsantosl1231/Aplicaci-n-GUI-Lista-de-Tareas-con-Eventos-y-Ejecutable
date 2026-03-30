import json
import os
from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.archivo = "tareas.json"
        self.tareas = []
        self.contador_id = 1
        self.cargar()

    def cargar(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, "r") as f:
                data = json.load(f)
                self.tareas = [Tarea.from_dict(t) for t in data]
                if self.tareas:
                    self.contador_id = max(t.id for t in self.tareas) + 1

    def guardar(self):
        with open(self.archivo, "w") as f:
            json.dump([t.to_dict() for t in self.tareas], f, indent=4)

    def agregar_tarea(self, descripcion):
        tarea = Tarea(self.contador_id, descripcion)
        self.tareas.append(tarea)
        self.contador_id += 1
        self.guardar()
        return tarea

    def obtener_tareas(self):
        return self.tareas

    def completar_tarea(self, id):
        for tarea in self.tareas:
            if tarea.id == id:
                tarea.marcar_completada()
                self.guardar()
                return tarea
        return None

    def eliminar_tarea(self, id):
        self.tareas = [t for t in self.tareas if t.id != id]
        self.guardar()
