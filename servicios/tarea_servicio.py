from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.tareas = []
        self.contador_id = 1

    def agregar_tarea(self, descripcion):
        if descripcion.strip():
            nueva_tarea = Tarea(self.contador_id, descripcion)
            self.tareas.append(nueva_tarea)
            self.contador_id += 1
            return nueva_tarea
        return None

    def eliminar_tarea(self, index):
        if 0 <= index < len(self.tareas):
            return self.tareas.pop(index)

    def marcar_completada(self, index):
        if 0 <= index < len(self.tareas):
            self.tareas[index].completada = True
            return self.tareas[index]