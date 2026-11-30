import unittest
 
from gestor_tareas import GestorTareas
 
class TestgestorTareas(unittest.TestCase):
     def setUp(self):
         self.gestor = GestorTareas()
         
     def test_agregar_tarea(self):
         self.gestor.agregar_tarea('Estudiar para el examen')
         self.assertEqual(len(self.gestor.listar_tareas()), 1)
         
     def test_agregar_tarea_vacia_de_error(self):
        with self.assertRaises(ValueError):
            self.gestor.agregar_tarea('  ')
            
     def test_tarea_nueva_no_completada(self):
         tarea= self.gestor.agregar_tarea('Hacer la tarea')
         self.assertFalse(tarea['completada'])
    
     def test_completar_tarea(self):
         tarea = self.gestor.agregar_tarea('Hacer la tarea')
         self.gestor.completar_tarea(tarea['id'])
         self.assertTrue(self.gestor.listar_tareas()[0]['completada'])