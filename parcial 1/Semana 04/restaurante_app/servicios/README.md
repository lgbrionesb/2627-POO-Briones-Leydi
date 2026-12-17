# Servicios

Esta carpeta contiene la lógica que administra la información de la aplicación.

## Clase `Restaurante`

La clase definida en `restaurante.py` guarda el nombre del restaurante y mantiene listas de productos y clientes. Sus métodos permiten agregar productos, registrar clientes y mostrar los elementos registrados. Recibe objetos de las clases `Producto` y `Cliente`, definidas en `modelos/`.

El servicio no crea los datos de demostración: esa responsabilidad corresponde a `main.py`, que utiliza sus métodos para mostrar el funcionamiento del sistema.
