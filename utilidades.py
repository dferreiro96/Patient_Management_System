from datetime import date, datetime
from menus import fecha_de_chequeo

def validar_nombre(mensaje):
    while True:
        nombre = pedir_texto(mensaje) .title()
        if len(nombre) < 3 or any(c.isdigit() for c in nombre):
            print(
                "\nEl nombre debe tener más de 3 caracteres, y contener únicamente letras."
            )
            continue
        return nombre


def escoger_opcion(mensaje, opciones):
    while True:
        try:
            opcion = int(input(mensaje))
            if opcion not in opciones:
                print("\nFuera de rango")
                continue
            else:
                return opcion
        except ValueError:
            print("\nIntroduzca un número válido")


def pedir_edad(mensaje):
    while True:
        try:
            edad = int(input(mensaje))
            if edad < 0 or edad > 120:
                print("Introduzca un valor válido de edad (0-120).")
                continue
            return edad
        except ValueError:
            print("Introduzca un valor válido de edad.")


def pedir_texto(mensaje):
    nombre = input(mensaje).strip()
    return nombre


def pedir_sexo():
    while True:
        sexo = input("Introduzca el sexo (F/M): ").strip().title()
        if sexo not in ("M", "F"):
            print("Introduzca 'F' para femenino o 'M' para masculino según corresponda")
            continue
        return sexo


def pedir_nombre(mensaje):
    while True:
        nombre =  input(mensaje).title().strip()
        if nombre:
            return nombre
        else:
            print("\nDebe introducir un nombre válido")


def pedir_numero_historia_clinica():
    while True:
        try:
            historia = int(
                input("\nIntroduzca el número de historia clínica a buscar: ")
            )
        except ValueError:
            print("\nNo válido. Introduzca un número entre 1 y 100000")
            continue
        if historia < 0 or historia > 100000:
            print("\nNo válido. Introduzca un número entre 1 y 100000")
            continue
        return historia


def modificar_generica(funcion, mensaje, mensaje2):
    if funcion:
        print(f"\nHa editado {mensaje} correctamente.\n")
    else:
        print(f"\nYa existe un contacto con {mensaje2}\n")


def confirmacion_borrar(mensaje):
    while True:
        seguro = input(mensaje).strip().lower()
        if seguro in ("s", "si", "sí"):
            return True
        elif seguro in ("n", "no"):
            return False
        else:
            print("\nNo válido")

def pedir_fecha_de_ultimo_chequeo():
    fecha_de_chequeo()
    hoy = date.today()
    opcion = escoger_opcion("\nSeleccionar fecha: ", [1,2])
    if opcion == 1:
        return hoy
    else:
        while True:
            texto = input("\nFecha de último chequeo (DD/MM/YYYY): ").strip()
            try:
                fecha = datetime.strptime(texto, "%d/%m/%Y").date()
            except ValueError:
                print(
                    "\n[!] Fecha no válida. Use el formato DD/MM/YYYY y asegúrese "
                    "de que la fecha exista (ej. 30/02 no es válida)."
                )
                continue
    
            if fecha > hoy:
                print("\n[!] La fecha no puede ser posterior a hoy.")
                continue
    
            return fecha

   

