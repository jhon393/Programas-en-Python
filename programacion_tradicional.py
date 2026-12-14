def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie: ").strip()
    edad = int(input("Ingrese la edad en años: "))
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()