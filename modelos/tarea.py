class Tarea:
    def __init__(self, id, descripcion, completado=False):
        self.id = id
        self.descripcion = descripcion
        self.completado = completado

    def marcar_completada(self):
        self.completado = True

    def to_dict(self):
        return {
            "id": self.id,
            "descripcion": self.descripcion,
            "completado": self.completado
        }

    @staticmethod
    def from_dict(data):
        return Tarea(data["id"], data["descripcion"], data["completado"])
