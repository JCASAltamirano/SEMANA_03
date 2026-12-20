# Tarea Semana 3 - Programacion Orientada a Objetos
# Archivo principal donde se crean los objetos y se prueban sus metodos

from mascota import Mascota

# Creamos dos objetos diferentes de la clase Mascota
mascota1 = Mascota("Max", "Perro", 4)
mascota2 = Mascota("Luna", "Gato", 2)

# Mostramos la informacion y ejecutamos los metodos de cada objeto
print("=== Registro de mascotas (POO) ===")

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
