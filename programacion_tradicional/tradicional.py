# Tarea Semana 3 - Programacion Tradicional
# Programa para registrar y mostrar los datos de una mascota usando solo funciones

def registrar_mascota():
    # Pedimos los datos por teclado y los guardamos en variables
    print("=== Registro de mascota ===")
    nombre = input("Ingresa el nombre de la mascota: ")
    especie = input("Ingresa la especie (ej. perro, gato, ave): ")
    edad = input("Ingresa la edad (en años): ")
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    # Mostramos la informacion de forma ordenada
    print("\n--- Datos de la mascota ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("---------------------------")


# Ejecucion principal del programa
nombre_m, especie_m, edad_m = registrar_mascota()
mostrar_mascota(nombre_m, especie_m, edad_m)
