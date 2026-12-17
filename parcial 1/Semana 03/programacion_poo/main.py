"""Crea objetos de Mascota y ejecuta sus métodos."""

from mascota import Mascota


if __name__ == "__main__":
    # Se crean dos objetos independientes con datos propios.
    mascota_uno = Mascota("Luna", "Perro", 3)
    mascota_dos = Mascota("Milo", "Gato", 2)

    mascotas = [mascota_uno, mascota_dos]

    for numero, mascota in enumerate(mascotas, start=1):
        print(f"\nMascota {numero}")
        mascota.mostrar_informacion()
        print("Sonido:", end=" ")
        mascota.hacer_sonido()
