# Pequeño-TP-de-prueba
Este es un TP simple creado por mi para afianzar conceptos básicos de Python. Cualquier persona que desee usarlo es bienvenido. No es necesario pedir permisos.


---
---
---


# TP: "Calculadora con memoria"


![](icono.png)


La idea de este TP es la de desarrollar un programa que simule el uso de una calculadora manejandose exclusivamente mediante entradas (inputs) del usuario. Como queremos que esta pueda ser usada por distintas personas en simultáneo. decidimos que la mejor opción sería mediante un sistema de usuarios que nos permite guardar el historial de las operaciones realizadas por cada uno.


## Tu tarea:


Ante esta necesidad, se te encomienda la tarea de desarrollar esta calculadora la cual debe incluir una `interfaz`, la posibilidad de `recibir entradas` y `realizar operaciones` según las entradas recibidas.


# Objetivos del TP


Implementar un programa con interfaz que permita a un usuario:


- **Gestión de usuarios**: Crear, ver y eliminar usuarios.
- **Realizar operaciones**: Seleccionar un usuario, realizar operaciones y guardarlas en su historial.
- **Manejo de errores**: Poder recuperarse de errores de entrada o de lógica sin que el programa cierre de golpe.


## A tener en consideración:


- Las líneas <span style="color: green">VERDES</span> representan la salida (output).
- Las líneas <span style="color: yellow">AMARILLAS</span> representan la entrada (input).
- Las líneas <span style="color: red">ROJAS</span> representan los errores.
- Las partes **BLANCAS** (menos el título) representan lo que escribe el usuario.


---


# Menú principal


Cuando se inicial el programa, se debe de mostrar un menú con las diferentes opciones que el usuario puede realizar:


<img width="445" height="172" alt="image" src="https://github.com/user-attachments/assets/0e6a5a04-d6da-4efd-ba3f-296d83e67529" />


El programa solamente debe finalizar si se selecciona la opción `Salir` del menú principal, no debe finalizar de ninguna otra forma (incluyendo crasheos):


<img width="437" height="174" alt="image" src="https://github.com/user-attachments/assets/9ab76d59-8e57-451e-a2f0-ce4ebe05b2ae" />


Si se elige una opción inválida (no número o fuera de rango), se debe de mostrar `MSG_ERROR_ENTRADA` y volver a mostrar las opciones:


<img width="451" height="327" alt="image" src="https://github.com/user-attachments/assets/b7f8dac0-adcf-4a5d-a295-a580b968bd9a" />


---


# Retroceder


Si el usuario ingresa como entrada `CAR_RETROCESO`, el programa deberá regresar el menú sin importar en qué submenú se encuentre:


<img width="447" height="329" alt="image" src="https://github.com/user-attachments/assets/99cae9c8-bbf3-49e7-a4a8-98618f67c076" />


---


# Calcular


Esta opción le permite al usuario realizar una operación lógica y guardarla en el historial correspondiente.


## Comportamiento


Al seleccionar esta opción, el programa mostrará los usuarios disponibles que se pueden seleccionar en orden alfabético.


Se selecciona uno y el programa pide un numero, una operación lógica de las disponibles (+ - * / %) y otro número. Si un parámetro no es válido, como un no número o operador invalido, se le vuelve a pedir la entrada. Una vez elegidos los parámetros, se deberá mostrar la operación junto con su resultado y almacenar esa operación en el historial del usuario seleccionado con anterioridad.


Si se excede el límite de operaciones en el historial de un usuario marcado por `CANT_HISTORIAL`, entonces se debe de eliminar la operación más antigua realizada por ese usuario para dar lugar a la realizada recientemente.


## Ejemplos de uso


<img width="443" height="498" alt="image" src="https://github.com/user-attachments/assets/f6aba7e0-5c84-4d21-b019-ea91ac894be2" />


Si la selección es inválida (números fuera de rango, no numeros o operadores invalidos), se debera de mostrar su respectivo mensaje de error:


<img width="444" height="309" alt="image" src="https://github.com/user-attachments/assets/5bc9dd8a-23f8-4e45-a0a5-bb5026bd92cf" />


---


# Crear usuario


Al seleccionar esta opción, el programa le pedirá al usuario que ingrese un nombre, si el nombre no se encuentra registrado, entonces lo hace, caso contrario muestra un mensaje de error y vuelve a pedir la entrada.


<img width="454" height="406" alt="image" src="https://github.com/user-attachments/assets/3d0cfa49-7b3a-4223-b80d-26487102e76a" />


---


# Ver historial


Al seleccionar esta opción, se muestran todos los usuarios registrados en el programa junto con sus historiales registrados desde la operación más reciente hasta la más antigua (menor o igual a `CANT_HISTORIAL`):


<img width="747" height="390" alt="image" src="https://github.com/user-attachments/assets/357cdd6b-ac26-4b6b-b34f-d81d923c198f" />


Si no hay usuarios se muestra `MSG_ERROR_SIN_USUARIOS`:


<img width="449" height="327" alt="image" src="https://github.com/user-attachments/assets/2dc25adb-71d2-407a-8787-396c8e52b979" />


---


# Borrar usuario


Al seleccionar esta opción, se le pide al usuario que ingrese el nombre del usuario que desea eliminar, si lo encuentra lo elimina, caso contrario muestra su respectivo mensaje de error y vuelve a pedir la entrada:


<img width="482" height="409" alt="image" src="https://github.com/user-attachments/assets/ec4c519f-3603-400e-b8b5-dd5a709e77ab" />


Si no hay usuarios se muestra `MSG_ERROR_SIN_USUARIOS`:


<img width="452" height="327" alt="image" src="https://github.com/user-attachments/assets/368d8d4b-126d-451f-b04e-ea7e051e7719" />


---


# Requisitos a cumplir


- El programa no debe de finalizar en ningún momento a menos que explicitamente el usuario seleccione la opción SALIR. Esto incluye errores que finalizan la ejecución o excepciones que genere el programa.
- No se pueden usar variables globales, si constantes.
- No se puede importar ninguna biblioteca externa, todo lo necesario para que el programa funcione es nativo de python.
- NO IA (el aprendizaje lo tienen que adquirir ustedes, no el LLM).


---


# Recomendaciones


- Se pueden crear archivos auxiliares para, por ejemplo, separar la lógica del programa de la parte del dibujado. Lo recomendable es que hagan esto de tener en `main.py` todo lo relacionado a las entradas y salidas y tener en un archivo aparte (como `logica.py` por ejemplo) todo lo relacionado con las operaciones que realice el programa.
- Es muy recomendable, y siempre se va a incentivar, el uso de constantes.


# Material


- `calculadora.py` contiene el main del programa (aca es en donde se inicia).
- `constantes.py` contiene las constantes que se usan en este proyecto.
