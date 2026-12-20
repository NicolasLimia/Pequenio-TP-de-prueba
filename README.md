# Pequeño-TP-de-prueba
Este es un TP simple creado por mi para afianzar conceptos básicos de Python. Cualquier persona que desee usarlo es bienvenido. No es necesario pedir permisos.

---
---
---

# TP: "Calculadora con memoria"

La idea de este TP es la de desarrollar un programa que simule el uso de una calculadora manejandose exclusivamente mediante entradas (inputs) del usuario. Como queremos que esta pueda ser usada por distintas personas en simultaneo. decidimos que la mejor opción seria mediante un sistema de usuarios que nos permite guardar el historial de las operaciones realizadas por cada uno.

## Tu tarea:

Ante esta necesidad, se te encomienda la tarea de desarrollar esta calculadora la cual debe incluir una `interfaz`, la posibilidad de `recibir entradas` y `realizar operaciones` segun las entradas recibidas.

# Objetivos del TP

Implementar un programa con interfaz que permita a un usuario:

- **Gestión de usuarios**: Crear, ver y eliminar usuarios.
- **Realizar operaciones**: Seleccionar un usuario, realizar operaciones y guardarlas en su historial.
- **Manejo de errores**: Poder recuperarse de errores de entrada o de lógica sin que el programa cierre de golpe.

## A tener en consideración:

- Las lineas <span style="color: green">VERDES</span> representan la salida (output).
- Las lineas <span style="color: yellow">AMARILLAS</span> representan la entrada (input).
- Las lineas <span style="color: red">ROJAS</span> representan los errores.
- Las partes **BLANCAS** (menos el titulo) representan lo que escribe el usuario.

---

# Menú principal

Cuando se inicial el programa, se debe de mostrar un menú con las diferentes opciones que el usuario puede realizar:

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> |


El programa solamente debe finalizar si se selecciona la opcion `Salir` del menú principal, no debe finalizar de ninguna otra forma (incluyendo crasheos):

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 5 <br> <span style="color: green">Finalizando...</span> |


Si se elige una opción invalida (no numero o fuera de rango), se debe de mostrar `MSG_ERROR_ENTRADA` y volver a mostrar las opciciones:

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 9 <br> <span style="color: red">Selección invalida</span> <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span>|

---

# Retroceder

Si el usuario ingresa como entrada `CAR_RETROCESO`, el programa debera regresar el menú sin importar en que submenu se encuentre:

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 2 <br> <span style="color: yellow">Ingrese el nombre del usuario: </span> ** <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> |

---

# Calcular

Esta opcion le permite al usuario realizar una operacion logica y guardarla en el historial correspondiente.

## Comportamiento

Al seleccionar esta opcion, el programa mostrara los usuarios disponibles que se pueden seleccionar.

Se selecciona uno y el programa pide un numero, una operacion logica de las disponibles (+ - * / %) y otro numero. Una vez elegidos los parametros, se debera mostrar la operacion junto con su resultado y almacenar esa operacion en el historial del usuario seleccionado con anterioridad.

Si se excede el limite de operaciones en el historial de un usuario marcado por `CANT_HISTORIAL`, entonces se debe de eliminar la operacion mas antigua realizada por ese usuario para dar lugar a la realizada recientemente.

## Ejemplos de uso

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 1 <br> <span style="color: green">Usuarios disponibles:</span> <br> 1. Elcazador839k <br> 2. Laupatry <br> 3. Nicogamer64 <br> 4. Rexardi <br> <span style="color: yellow">>>></span> 3 <br> <span style="color: yellow">Ingrese un número:</span> 4 <br> <span style="color: yellow">Ingrese un operador lógico (+ - * / %):</span> + <br> <span style="color: yellow">Ingrese un número:</span> 2 <br> 4 + 2 = 6 <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> |

Si la seleccion es invalida (numeros fuera de rango, no numeros o operadores invalidos), se debera de mostrar su respectivo mensaje de error:

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 1 <br> <span style="color: green">Usuarios disponibles:</span> <br> 1. Elcazador839k <br> 2. Laupatry <br> 3. Nicogamer64 <br> 4. Rexardi <br> <span style="color: yellow">>>></span> 0 <br> <span style="color: red">Selección invalida</span> <br> <span style="color: yellow">>>></span> |

---

# Crear usuario

Al seleccionar esta opcion, el programa le pedira al usuario que ingrese un nombre, si el nombre no se encuentra registrado, entonces lo hace, caso contrario muestra un mensaje de error y vuelve a pedir la entrada.

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 2 <br> <span style="color: yellow">Ingrese el nombre del usuario: </span>Nicogamer64 <br> <span style="color: green">El usuario Nicogamer64 a sido creado exitosamente</span> <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 2 <br> <span style="color: yellow">Ingrese el nombre del usuario: </span>Nicogamer64 <br> <span style="color: red">Ya existe un usuario con ese nombre</span> <br> <span style="color: yellow">Ingrese el nombre del usuario: </span> |

---

# Ver historial

Al seleccionar esta opcion, se muestran todos los usuarios registrados en el programa junto con sus historiales registrados desde la operacion mas reciente hasta la mas antigua (menor o igual a `CANT_HISTORIAL`):

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 3 <br> Elcazador839k: ['5 + 5 = 10', '4 + 4 = 8', '3 + 3 = 6', '2 + 2 = 4', '1 + 1 = 2'] <br> Laupatry: ['6 * 7 = 42'] <br> Nicogamer64: ['9 % 2 = 1', '90 - 35 = 55', '40 / 3 = 13.333333333333334'] <br> Rexardi: [} <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> |

Si no hay usuarios se muestra `MSG_ERROR_SIN_USUARIOS`:

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 3 <br> <span style="color: red">No existen usuarios registrados</span> <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> |

---

# Borrar usuario

Al seleccionar esta opcion, se le pide al usuario que ingrese el nombre del usuario que desea eliminar, si lo encuentra lo elimina, caso contrario muestra su respectivo mensaje de error y vuelve a pedir la entrada:


| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 4 <br> <span style="color: yellow">Ingrese el nombre del usuario: </span>Elcazador839k <br> <span style="color: green">El usuario Elcazador839k a sido borrado exitosamente</span> <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 4 <br> <span style="color: yellow">Ingrese el nombre del usuario: </span>Elcazador839k <br> <span style="color: red">No existe un usuario con ese nombre</span> <br> <span style="color: yellow">Ingrese el nombre del usuario: </span> |

Si no hay usuarios se muestra `MSG_ERROR_SIN_USUARIOS`:

| |
| :--- |
| **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> 3 <br> <span style="color: red">No existen usuarios registrados</span> <br> **/////////////-_-CALCULADORA 3000-_-/////////////** <br><br> <span style="color: green">1) Calcular</span> <br> <span style="color: green">2) Crear usuario</span> <br> <span style="color: green">3) Ver historial</span> <br> <span style="color: green">4) Borrar usuario</span> <br> <span style="color: green">5) Salir</span> <br> <span style="color: yellow">>>></span> |

---

# Requisitos a cumplir

- El programa no debe de finalizar en ningún momento a menos que explicitamente el usuario seleccione la opcion SALIR. Esto incluye errores que finalizen la ejecucion o excepciones que genere el programa.
- No se pueden usar varia globales, si constantes.
- No se puede importar ninguna biblioteca externa, todo lo necesario para que el programa funcione es nativo de python.
- NO IA (el aprendizaje lo tienen que adquirir ustedes, no el LLM).

---

# Recomendaciones

- Se pueden crear archivos auxiliares para, por ejemplo, separar la logica del programa de la parte del dibujado. Lo recomendable es que hagan esto de tener en `main.py` todo lo relacionado a las entradas y salidas y tener en un archivo aparte (como `logica.py` por ejemplo) todo lo relacionado con las operaciones que realice el programa.
- Es muy recomendable, y siempre se va a incentivar, el uso de constantes.

# Material

- `calculadora.py` contiene el main del programa (aca es en donde se inicia).
- `constantes.py` contiene las constantes que se usan en este proyecto.
