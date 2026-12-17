"""Registro de una mascota mediante programación tradicional."""


def registrar_mascota():
    """Solicita los datos de una mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: ").strip())
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra la información registrada de la mascota."""
    print("\nInformación de la mascota")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


if __name__ == "__main__":
    datos_mascota = registrar_mascota()
    mostrar_informacion(*datos_mascota)
