class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.siguiente_id = 1

    def agregar_tarea(self, titulo):

        if not titulo or not titulo.strip():
            raise ValueError('El titulo no puede estar vacio')
            

        tarea = { 
            'id': self.siguiente_id,
            'titulo': titulo.strip(),
            'completada': False,
        }
    
        self.tareas.append(tarea)
        self.siguiente_id += 1
        return tarea
        
    def listar_tareas(self):
     return list(self.tareas)

    def completar_tarea(self, id_tarea):
         for tarea in self.tareas:
             if tarea['id'] == id_tarea:
                 tarea['completada'] = True
                 return tarea
         raise ValueError(f'No existe la tarea {id_tarea}')