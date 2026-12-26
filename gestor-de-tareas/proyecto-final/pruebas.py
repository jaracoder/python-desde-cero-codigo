# pruebas.py
import gestor

tareas = []
assert gestor.buscar(tareas, "") == []

gestor.agregar(tareas, "Comprar pan")
gestor.agregar(tareas, "Llamar a Eva")
assert gestor.completar(tareas, "1") == "Comprar pan"
assert gestor.buscar(tareas, "PAN") == ["1. [x] Comprar pan"]
assert gestor.buscar(tareas, "luz") == []

for numero in ["0", "3", "-1", "1.5", "dos", ""]:
    try:
        gestor.borrar(tareas, numero)
    except ValueError:
        print("Rechazado:", repr(numero))
assert len(tareas) == 2

gestor.guardar(tareas, "prueba.json")
assert gestor.cargar("prueba.json") == tareas
assert gestor.cargar("no-existe.json") == []

assert gestor.borrar(tareas, "1") == "Comprar pan"
assert gestor.buscar(tareas, "") == ["1. [ ] Llamar a Eva"]
print("Todas las pruebas son correctas")