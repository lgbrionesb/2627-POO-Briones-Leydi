# Programación orientada a objetos

Esta carpeta contiene una solución basada en clases y objetos.

## Archivos

- `mascota.py`: define la clase `Mascota`.
- `main.py`: crea objetos a partir de la clase y ejecuta sus métodos.
- `__pycache__/`: carpeta generada automáticamente por Python al interpretar los archivos. No contiene código fuente que deba modificarse.

## Clase Mascota

La clase `Mascota` representa una mascota dentro del programa.

### Atributos

- `nombre`: nombre de la mascota.
- `especie`: tipo de animal.
- `edad`: edad expresada en años.

### Métodos

- `mostrar_informacion()`: muestra los atributos del objeto.
- `hacer_sonido()`: presenta un sonido según la especie. Si la especie no está registrada, muestra un sonido general.

El método `__init__()` actúa como constructor y asigna los valores recibidos a los atributos del nuevo objeto.

## Ejecución

Desde la raíz del repositorio:

```bash
python "parcial 1/Semana 03/programacion_poo/main.py"
```

El archivo `main.py` crea dos objetos independientes: Luna, un perro de 3 años, y Milo, un gato de 2 años. Después recorre una lista de mascotas y muestra la información y el sonido de cada una.
