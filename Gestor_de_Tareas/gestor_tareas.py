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

    def _buscar_tarea(self, id_tarea):
      for tarea in self.tareas:
        if tarea['id'] == id_tarea:
            return tarea

        raise ValueError(f'No existe la tarea {id_tarea}')

    def completar_tarea(self, id_tarea):
       tarea = self._buscar_tarea(id_tarea)
       tarea['completada'] = True
       
       return tarea

    def eliminar_tarea(self, id_tarea):
      tarea = self._buscar_tarea(id_tarea)
      self.tareas.remove(tarea)
def mostrar_tareas(gestor):
   tareas = gestor.listar_tareas()
   if not tareas:
      print("No hay tareas todavia.")
      return
   for t in tareas:
      marca = "[X]" if t["completada"] else "[ ]"
      print(f'{t["id"]}. {marca} {t["titulo"]}' )

def main():
   gestor = GestorTareas()
   while True:
      print("\n--- GESTOR DE TAREAS ---")
      print("1. Agregar tareas")
      print("3. Ver tareas")
      print("3. Completar tarea")
      print("4. Eliminar tarea")
      print("5. salir")
      opcion = input("Elige una opcion: ").strip()

      try:
         if opcion == "1":
            gestor.agregar_tarea(input("Titulo de la tarea: "))
            print("Tarea agregada.")
         elif opcion == "2":
                 mostrar_tareas(gestor)
         elif opcion == "3":
                 gestor.completar_tarea(int(input("Numero de la tarea: ")))
         elif opcion == "4":
                 gestor.eliminar_tarea(int(input("Numero de la tarea: ")))
                 print("Tarea completada.")
         elif opcion == "5":
             print("Hasta luego!")
             break
         else:
             print("Opcion no valida.")
      except ValueError as error:
          print(f"Error: {error}")
 
 
   if __name__ == "__main__":
       main()                          









