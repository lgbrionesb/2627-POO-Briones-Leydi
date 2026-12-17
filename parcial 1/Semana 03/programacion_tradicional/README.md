# Programación tradicional

Esta carpeta contiene una solución basada en variables y funciones.

## Archivo

- `tradicional.py`: programa que registra los datos de una mascota y los muestra en pantalla.

## Funcionamiento

El programa utiliza dos funciones:

- `registrar_mascota()`: solicita el nombre, la especie y la edad. También valida que la edad sea un número entero mayor o igual que cero.
- `mostrar_informacion(nombre, especie, edad)`: recibe los datos como parámetros y los presenta al usuario.

Los datos se devuelven desde `registrar_mascota()` como una tupla y se pasan a `mostrar_informacion()` mediante el operador `*`.

## Conceptos utilizados

- Entrada de datos con `input()`.
- Validación de datos con `while`, `try` y `except`.
- Organización del código en funciones.
- Paso de valores mediante parámetros.
- Ejecución principal protegida por `if __name__ == "__main__"`.

## Ejecución

Desde la raíz del repositorio:

```bash
python "parcial 1/Semana 03/programacion_tradicional/tradicional.py"
```
