# Tarea Semana 3: Comparación entre programación tradicional y POO

## Objetivo

Comparar dos formas de resolver el mismo problema: registrar y mostrar información de mascotas.

Las soluciones se encuentran en las siguientes carpetas:

| Carpeta | Técnica | Propósito |
| --- | --- | --- |
| [`programacion_tradicional/`](programacion_tradicional/) | Programación tradicional | Guarda los datos en variables y los procesa con funciones. |
| [`programacion_poo/`](programacion_poo/) | Programación orientada a objetos | Organiza los datos y las acciones dentro de la clase `Mascota`. |

## Contenido

- `programacion_tradicional/tradicional.py`: solicita una mascota al usuario y muestra sus datos.
- `programacion_poo/mascota.py`: contiene la clase `Mascota`, sus atributos y métodos.
- `programacion_poo/main.py`: crea dos objetos `Mascota` y muestra su información.

## Conceptos comparados

En la programación tradicional, los datos (`nombre`, `especie` y `edad`) se reciben y se pasan como parámetros entre funciones. Es una solución sencilla y adecuada para programas pequeños.

En la programación orientada a objetos, una clase representa el concepto de mascota. Cada objeto creado a partir de ella conserva sus propios datos y puede utilizar los métodos `mostrar_informacion()` y `hacer_sonido()`.

La POO resulta más organizada para ampliar el programa, porque permite reutilizar la misma estructura para crear muchas mascotas sin copiar funciones.

## Ejecución

Desde la raíz del repositorio, ejecuta los dos programas con:

```bash
python "parcial 1/Semana 03/programacion_tradicional/tradicional.py"
python "parcial 1/Semana 03/programacion_poo/main.py"
```
