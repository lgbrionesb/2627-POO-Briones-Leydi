# Modelos

Esta carpeta contiene las clases que describen los elementos principales del restaurante. Cada clase inicializa sus propios atributos mediante `__init__()` y define `__str__()` para presentar sus objetos como texto.

## Clases

- `Producto`, en `producto.py`: representa un producto del restaurante con nombre, categoría y precio.
- `Cliente`, en `cliente.py`: representa un cliente con nombre y teléfono.

Estos modelos representan los datos; el registro y la presentación de colecciones se delegan a la clase `Restaurante`, ubicada en `servicios/`.
