# Clase Mascota para el enfoque de Programacion Orientada a Objetos

class Mascota:
    # Constructor para inicializar los atributos de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion del objeto
    def mostrar_informacion(self):
        print("--- Datos de la mascota ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para simular el sonido segun la especie
    def hacer_sonido(self):
        especie_min = self.especie.lower()
        if especie_min == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif especie_min == "gato":
            print(self.nombre, "dice: ¡Miau!")
        elif especie_min == "ave" or especie_min == "pajaro":
            print(self.nombre, "dice: ¡Pio pio!")
        else:
            print(self.nombre, "hace un sonido.")
        print("---------------------------")
