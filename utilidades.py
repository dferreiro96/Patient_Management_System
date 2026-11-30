from clases import Hospital
def validar_nombre(mensaje):
    while True:
        nombre = pedir_texto(mensaje)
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
        sexo = input("Introduzca el sexo (F/M): ") .strip() .title()
        if sexo not in ("M", "F"):
            print("Introduzca 'F' para femenino o 'M' para masculino según corresponda")
            continue
        return sexo
    
def pedir_historia_clinica(centro:Hospital):
    while True:
        historia = int(input("Historia clínica: "))
        if historia < 0 or historia > 100000:
            print("No válido")
            continue
        if any (historia == p.historia for p in centro.lista_pacientes):
            print("Ya existe un paciente registrado con esa HC")
        return historia