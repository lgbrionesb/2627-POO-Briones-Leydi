"""Punto de entrada: crea datos de ejemplo y demuestra el servicio."""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


if __name__ == "__main__":
    # Se crea el restaurante y se registran algunos datos de ejemplo.
    restaurante = Restaurante("Sabores de Casa")
    restaurante.agregar_producto(Producto("Seco de pollo", "Plato", 4.50))
    restaurante.agregar_producto(Producto("Jugo de naranjilla", "Bebida", 1.75))
    restaurante.registrar_cliente(Cliente("Ana Perez", "0991234567"))
    restaurante.registrar_cliente(Cliente("Luis Gomez", "0987654321"))

    print(f"Restaurante: {restaurante.nombre}\n")
    restaurante.mostrar_productos()
    print()
    restaurante.mostrar_clientes()
