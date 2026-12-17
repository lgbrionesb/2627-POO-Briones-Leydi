# Tarea Semana 4: Sistema de gestión de restaurante

**Estudiante:** Leydi Briones

## Descripción

Programa sencillo para representar productos y clientes de un restaurante. La clase `Restaurante` registra productos y clientes y muestra la información almacenada. El ejemplo se ejecuta desde `main.py` y no requiere interacción ni dependencias externas.

## Estructura del proyecto

```text
Semana 04/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

- `modelos/producto.py`: define los datos y la representación de un producto.
- `modelos/cliente.py`: define los datos y la representación de un cliente.
- `servicios/restaurante.py`: administra los productos y clientes registrados.
- `main.py`: crea los objetos, los registra en el restaurante y muestra los resultados.

## Ejecución

Desde la raíz del repositorio:

```bash
python "parcial 1/Semana 04/restaurante_app/main.py"
```

## Reflexión

La modularización separa los datos de las operaciones que los gestionan, haciendo que el código sea más fácil de entender, mantener y ampliar. También permite que cada archivo tenga una responsabilidad clara y que sus clases se reutilicen mediante importaciones.
