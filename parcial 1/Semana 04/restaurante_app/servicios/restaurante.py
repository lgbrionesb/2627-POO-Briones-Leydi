"""Servicio que administra los productos y clientes del restaurante."""


class Restaurante:
    """Registra y presenta la información básica del restaurante."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("Productos disponibles:")
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        print("Clientes registrados:")
        for cliente in self.clientes:
            print(f"- {cliente}")
