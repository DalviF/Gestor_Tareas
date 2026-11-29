class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.siguientre_id = 1

        def agregar_tarea(self, titullo):
            tarea = { 
                if not titulo or not titulo.strip():
                raise ValueError('El titulo no puede estar vacio')
                'id': self.siguiente_id,
                'titulo': titulo.strip(),
                'completada': False,
            }
            self.tareas.append(tarea)
            self.siguiente_id += 1
            return tarea
        def listar_tareas(self):
            return list(self.tareas)