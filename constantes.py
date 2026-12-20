"""
Acá van todos los datos que van a permancer constantes durante todo el proyecto,
como lo pueden ser plantillas, valores, etc.
"""

# ------ COLORES ------
ROJO = "\033[31m"
VERDE = "\033[32m"
AMARILLO = "\033[33m"
RESET = "\033[0m"

# ------ VALORES ------
CAR_RETROCESO = "**"

CANT_HISTORIAL = 5

# ------ PLANTILLAS -----
PLANTILLA_MENU = (
    f"{RESET}/////////////-_-CALCULADORA 3000-_-/////////////\n"
    f"{VERDE}\n"
    "1) Calcular\n"
    "2) Crear usuario\n"
    "3) Ver historial\n"
    "4) Borrar usuario\n"
    f"5) Salir{RESET}"
)

PLANTILLA_ENTRADA = f"{AMARILLO}>>> {RESET}"

PLANTILLA_SALIR = f"{VERDE}Finalizando...{RESET}"


# ------- MENSAJES -------
MSG_ERROR_ENTRADA = f"{ROJO}Selección invalida{RESET}"

MSG_HEADER_USUARIOS = f"{VERDE}Usuarios disponibles:{RESET}"

MSG_ERROR_SIN_USUARIOS = f"{ROJO}No existen usuarios registrados{RESET}"

MSG_ERROR_USUARIO_EXISTENTE = f"{ROJO}Ya existe un usuario con ese nombre{RESET}"

MSG_ERROR_USUARIO_INEXISTENTE = f"{ROJO}No existe un usuario con ese nombre{RESET}"

MSG_ENTRADA_USUARIO = f"{AMARILLO}Ingrese el nombre del usuario: {RESET}"

MSG_USUARIO_CREADO = (
    f"{VERDE}" "El usuario {nombre_usuario} a sido creado exitosamente" f"{RESET}"
)

MSG_USUARIO_BORRADO = (
    f"{VERDE}" "El usuario {nombre_usuario} a sido borrado exitosamente" f"{RESET}"
)

MSG_NUMERO = f"{AMARILLO}Ingrese un número: {RESET}"

MSG_OPERADOR = f"{AMARILLO}Ingrese un operador lógico (+ - * / %): {RESET}"

MSG_ERROR_DIVISION_0 = f"{AMARILLO}No se puede dividir por 0{RESET}"
