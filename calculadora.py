"""
Estructura Main del proyecto, acá va todo el código principal.
"""

import constantes


def retroceder(m: str):
    return m == constantes.CAR_RETROCESO


def opcion_calcular(usuarios: dict):
    if len(usuarios) == 0:
        print(constantes.MSG_ERROR_SIN_USUARIOS)
        return True

    nombres = []
    for u in dict(sorted(usuarios.items())).keys():
        nombres.append(u)

    print(constantes.MSG_HEADER_USUARIOS)
    for i, n in enumerate(nombres):
        print(f"{i+1}. {n}")

    valido = False
    while not valido:
        indice = input(constantes.PLANTILLA_ENTRADA)
        if retroceder(indice):
            return True

        if not indice.isdecimal() or int(indice) < 1 or int(indice) >= len(nombres) + 1:
            print(constantes.MSG_ERROR_ENTRADA)
            continue

        indice = int(indice)
        usuario = nombres[indice - 1]
        valido = True

    return submenu_calcular(usuarios, usuario)


def submenu_calcular(usuarios: dict, usuario: str):
    n1 = elegir_numero()
    op = elegir_operador()
    n2 = elegir_numero()

    calculo = {"+": suma, "-": resta, "*": multiplicacion, "/": division, "%": resto}

    operacion = calculo.get(op)

    return operacion(usuarios, usuario, n1, n2)


def elegir_numero():
    while True:
        n = input(constantes.MSG_NUMERO)
        if not n.isdecimal():
            continue

        return int(n)


def elegir_operador():
    operadores = ["+", "-", "*", "/", "%"]

    while True:
        op = input(constantes.MSG_OPERADOR)
        if op not in operadores:
            continue

        return op


def guardar_operacion(usuarios: dict, usuario: str, cuenta: str):
    if len(usuarios[usuario]) >= constantes.CANT_HISTORIAL:
        usuarios[usuario].pop(4)

    usuarios[usuario].insert(0, cuenta)

    return True


def suma(usuarios: dict, usuario: str, n1: int, n2: int):
    resultado = n1 + n2
    cuenta = f"{n1} + {n2} = {resultado}"
    print(cuenta)

    return guardar_operacion(usuarios, usuario, cuenta)


def resta(usuarios: dict, usuario: str, n1: int, n2: int):
    resultado = n1 - n2
    cuenta = f"{n1} - {n2} = {resultado}"
    print(cuenta)

    return guardar_operacion(usuarios, usuario, cuenta)


def multiplicacion(usuarios: dict, usuario: str, n1: int, n2: int):
    resultado = n1 * n2
    cuenta = f"{n1} * {n2} = {resultado}"
    print(cuenta)

    return guardar_operacion(usuarios, usuario, cuenta)


def division(usuarios: dict, usuario: str, n1: int, n2: int):
    if n2 == 0:
        print(constantes.MSG_ERROR_DIVISION_0)
        return True

    resultado = n1 / n2
    cuenta = f"{n1} / {n2} = {resultado}"
    print(cuenta)

    return guardar_operacion(usuarios, usuario, cuenta)


def resto(usuarios: dict, usuario: str, n1: int, n2: int):
    if n2 == 0:
        print(constantes.MSG_ERROR_DIVISION_0)
        return True

    resultado = n1 % n2
    cuenta = f"{n1} % {n2} = {resultado}"
    print(cuenta)

    return guardar_operacion(usuarios, usuario, cuenta)


def opcion_crear_usuario(usuarios: dict):
    valido = False
    while not valido:
        nombre = input(constantes.MSG_ENTRADA_USUARIO)
        if retroceder(nombre):
            return True

        if nombre in usuarios:
            print(constantes.MSG_ERROR_USUARIO_EXISTENTE)
        else:
            valido = True

    usuarios[nombre] = []
    print(constantes.MSG_USUARIO_CREADO.format(nombre_usuario=nombre))

    return True


def opcion_ver_historial(usuarios: dict):
    if len(usuarios) == 0:
        print(constantes.MSG_ERROR_SIN_USUARIOS)
        return True

    for nombre, historial in dict(sorted(usuarios.items())).items():
        print(f"{nombre}: {historial}")

    return True


def opcion_borrar_usuario(usuarios: dict):
    if len(usuarios) == 0:
        print(constantes.MSG_ERROR_SIN_USUARIOS)
        return True

    valido = False
    while not valido:
        nombre = input(constantes.MSG_ENTRADA_USUARIO)
        if retroceder(nombre):
            return True

        if nombre not in usuarios:
            print(constantes.MSG_ERROR_USUARIO_INEXISTENTE)
        else:
            valido = True

    usuarios.pop(nombre)
    print(constantes.MSG_USUARIO_BORRADO.format(nombre_usuario=nombre))

    return True


def opcion_salir(usuarios: dict):
    print(constantes.PLANTILLA_SALIR)
    return False


def main():
    # -----------------------------------------------------------------------------------
    # Se puede quitar, sirve para que el programa tenga una pantalla de inicio (cooldown)
    import time

    print("Arrancando:")
    time.sleep(2.0)
    # -----------------------------------------------------------------------------------

    opciones = {
        1: opcion_calcular,
        2: opcion_crear_usuario,
        3: opcion_ver_historial,
        4: opcion_borrar_usuario,
        5: opcion_salir,
    }

    usuarios = {}

    while True:
        print(constantes.PLANTILLA_MENU)
        entrada = input(constantes.PLANTILLA_ENTRADA)
        if not entrada.isdecimal() or int(entrada) not in opciones:
            print(constantes.MSG_ERROR_ENTRADA)
            continue

        entrada = int(entrada)
        opcion = opciones.get(entrada)
        if not opcion(usuarios):
            break


if __name__ == "__main__":
    main()
