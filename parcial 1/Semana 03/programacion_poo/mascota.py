"""Define la clase Mascota utilizada en el programa orientado a objetos."""


class Mascota:
    """Representa una mascota mediante atributos y métodos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra la información almacenada en el objeto."""
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Ejecuta un sonido según la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau!",
            "gato": "¡Miau!",
            "ave": "¡Pío!",
            "conejo": "¡Cuic!",
        }
        especie = self.especie.lower()
        print(sonidos.get(especie, "¡Emitió un sonido!"))
