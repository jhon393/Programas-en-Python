# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

* **Estudiante:** [Tu Nombre Completo]

## Descripción de los programas
Se desarrollaron dos programas en Python para registrar y mostrar información básica de una mascota (nombre, especie y edad):
* **Programación tradicional (`programacion_tradicional/tradicional.py`):** utiliza funciones (`registrar_mascota`, `mostrar_informacion` y `main`) y variables para capturar datos por teclado y mostrarlos, sin usar clases ni objetos.
* **Programación orientada a objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`, instanciando al menos dos objetos desde `main.py`.

## Reflexión: Programación Tradicional vs. POO
En la programación tradicional, los datos y las funciones están separados y los valores se pasan de una función a otra, lo cual es sencillo para tareas pequeñas pero más difícil de escalar si crecen los datos o comportamientos. En la POO, la clase agrupa los datos (atributos) y acciones (métodos) en un mismo modelo y permite crear múltiples objetos independientes, haciendo el código más ordenado, reutilizable y fácil de mantener.