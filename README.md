# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** JUAN CARLOS ALTAMIRANO SOTO  
**Asignatura:** Programación Orientada a Objetos (Semana 3)

## Descripción del proyecto

En este repositorio se presentan dos programas en Python que resuelven el mismo problema: registrar y mostrar la información básica de una mascota (nombre, especie y edad), aplicando dos enfoques distintos.

### Estructura del repositorio

```text
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

- **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el problema usando únicamente variables y funciones (`registrar_mascota` y `mostrar_mascota`). Solicita los datos de la mascota por teclado y los imprime de forma organizada, sin usar clases ni objetos.
- **Programación Orientada a Objetos (`programacion_poo/`):** Divide el programa en dos archivos. En `mascota.py` se define la clase `Mascota` con sus atributos (`nombre`, `especie`, `edad`) y métodos (`mostrar_informacion()` y `hacer_sonido()`). En `main.py` se crean dos objetos diferentes (`mascota1` y `mascota2`) y se ejecutan sus métodos.

## Reflexión sobre las diferencias encontradas

Al hacer el mismo ejercicio de las dos formas se nota bastante la diferencia en cómo se organiza el código. En la **programación tradicional**, todo es más directo y rápido cuando se trata de algo pequeño, como pedir los datos de una sola mascota y mostrarlos en pantalla. Sin embargo, si uno quisiera manejar varias mascotas al mismo tiempo, tocaría crear muchas variables sueltas o ir pasando cada dato por separado entre funciones, lo que con el tiempo se vuelve desordenado.

En cambio, con la **Programación Orientada a Objetos**, al separar la clase `Mascota` en su propio archivo y crear objetos en `main.py`, el código queda mucho más ordenado y fácil de entender. Cada mascota guarda sus propios datos y tiene sus propios comportamientos en un solo lugar, así que agregar una tercera o cuarta mascota solo toma una línea más. Aunque al inicio requiere un poco más de estructura, la POO resulta mucho más práctica cuando el programa empieza a crecer.
