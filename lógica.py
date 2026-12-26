
from clases import (
    Hospital,
    Medico,
    Paciente,
)
from menus import (
    menu_agregar_paciente,
    menu_busqueda_de_especialistas,
    menu_busqueda_de_pacientes,
    menu_editar_por,
    menu_editar_por_especialistas,
    menu_eliminar,
    menu_escoger_sexo,
    menu_grados_armada,
    menu_grados_terrestres,
    menu_inicial_especialistas,
    menu_inicial_pacientes,
    menu_mostrar_especialistas,
    menu_mostrar_pacientes,
    menu_seleccionar_tipo_de_tropas,
    menu_seleccionar_tipo_de_tropas_modificado,
    menu_tipo_de_paciente,
    menu_tipo_de_paciente_aspirante,
)
from persistencia import (
    exportar_datos_especialistas,
    exportar_datos_pacientes,
)
from utilidades import (
    confirmacion_borrar,
    escoger_opcion,
    modificar_generica,
    pedir_fecha_de_ultimo_chequeo,
    pedir_nombre,
    pedir_numero_historia_clinica,
    pedir_texto,
    validar_nombre,
)


def pedir_historia_clinica(centro: Hospital):
    while True:
        try:
            historia = int(input("\nHistoria clínica: "))
        except ValueError:
            print("No válido")
            continue
        if historia < 0 or historia > 100000:
            print("No válido")
            continue
        if centro.comprobar_historia_clinica(historia):
            print("\nYa existe un paciente con esa HC")
            continue
        return str(historia)



def pedir_ci(centro: Hospital):
    while True:
        try:
            ci = int(input("\nCarné de identidad de 11 dígitos: "))
        except ValueError:
            print("No válido")
            continue
        if len(str(ci)) != 11:
            print("No válido")
            continue
        if centro.comprobar_si_ci_repetido(ci):
            print("\nYa existe un paciente con ese carné de identidad")
            continue
        return str(ci)
    



def pedir_ci_sin_validar():
    while True:
        try:
            ci = int(input("\nCarné de identidad de 11 dígitos: "))
        except ValueError:
            print("No válido")
            continue
        if len(str(ci)) != 11:
            print("No válido")
            continue
        return str(ci)


def validar_especialidad_medica(nombre_del_medico):
    especialidad = (
        validar_nombre(f"Introducir especialidad de {nombre_del_medico}: ")
        .strip()
        .title()
    )
    return especialidad


def gestionar_añadir_especialista(centro: Hospital):
    nombre_del_medico = centro.validar_medico()
    if nombre_del_medico is not None:
        especialidad = validar_especialidad_medica(nombre_del_medico)
        medico = Medico(nombre_del_medico, especialidad)
        centro.añadir_medico(medico)
        # guardar_datos(centro)
        print(f"\nSe ha contratado a {medico}")
        return True
    else:
        print("Ya existe un médico registrado con ese nombre")
        return False


def escoger_sexo():
    menu_escoger_sexo()
    opcion = escoger_opcion("\nOpción: ", [1, 2])
    if opcion == 1:
        return "M"
    elif opcion == 2:
        return "F"


def escoger_tropas():
    menu_seleccionar_tipo_de_tropas()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        grado = seleccionar_grados_terrestres()
        return grado
    elif opcion == 2:
        grado = seleccionar_grados_armada()
        return grado
    elif opcion == 3:
        grado = "Civil"
        return grado


def pedir_tipo_de_paciente_aspirante():
    menu_tipo_de_paciente_aspirante()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    clase_pacientes = {
        1: "Asp. PC.",
        2: "Asp. PH.",
        3: "Asp. PT.",
        4: "Asp. Buzo.",
        5: "Asp. NC.",
        6: "Asp. TMA.",
        7: "Asp. CTA.",
        8: "Asp. Nav.",
        9: "Asp. P_DRON.",
        10: "Asp. PB.",
        11: "Asp. PGM.",
        12: "Asp. Seg. V",
    }
    return clase_pacientes[opcion]


def pedir_tipo_de_paciente():
    menu_tipo_de_paciente()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14, 15])
    tipos = {
        1: "PC.",
        2: "PH.",
        3: "PT.",
        4: "Buzo.",
        5: "N/C.",
        6: "TMA.",
        7: "CTA.",
        8: "Nav.",
        9: "P_DRON.",
        10: "P/B.",
        11: "PGM.",
        12: "Seg. V.",
        13: "Sec.",
        14: "Aeromoza.",
        15: "Sobrecg.",
    }

    return tipos[opcion]


def datos_generales_del_paciente(centro: Hospital):
    entidad = pedir_texto("\nEntidad: ")
    grado = escoger_tropas()
    sexo = escoger_sexo()
    direccion = pedir_texto("\nDirección: ")
    while True:
        try:
            ci = pedir_ci(centro)
            fecha_de_nacimiento = Paciente.fecha_nacimiento_desde_carne(ci)
            break
        except ValueError:
            print("\nIntroduzca un carné de identidad válido")
    fecha_ultimo_chequeo = pedir_fecha_de_ultimo_chequeo()
    return entidad, grado, sexo, direccion, ci, fecha_de_nacimiento, fecha_ultimo_chequeo

     


def seleccionar_grados_terrestres():
    menu_grados_terrestres()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    grados = {
        1: "Cor.",
        2: "Tte Cor.",
        3: "May.",
        4: "Cap.",
        5: "1er Tte.",
        6: "Tte",
        7: "Sub Tte.",
        8: "SO.",
        9: "Comb.",
        10: "Sold.",
    }
    return grados[opcion]


def seleccionar_grados_armada():
    menu_grados_armada()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8])
    grados = [
        "Cap Navío.",
        "Cap Frag.",
        "Cap Corb.",
        "Tte Navío.",
        "Tte Frag.",
        "Tte Corb.",
        "Alférez.",
        "Marinero",
    ]
    return grados[opcion - 1]


def gestionar_ingresar_paciente(centro: Hospital):
    menu_agregar_paciente()
    opcion = escoger_opcion("\nOpción: ", [1,2,3])
    nombre = comprobar_nombre(centro)
    if opcion == 1:
        ingresar_paciente_aspirante(nombre, centro)
        return True
    elif opcion == 2:
        ingresar_paciente_anual(nombre, centro)
        return True
    else:
        return False



def comprobar_nombre(centro: Hospital):
    while True:
        nombre = validar_nombre("\nNombre del paciente: ")
        repetido = centro.validar_paciente(nombre)
        if repetido:
            confirmacion = confirmar_añadir_nombre_repetido(nombre)
            if confirmacion:
                return nombre
            continue
        return nombre



def ingresar_paciente_aspirante(nombre, centro: Hospital):
    tipo_de_paciente = pedir_tipo_de_paciente_aspirante()
    entidad, grado, sexo, direccion, ci, fecha_de_nacimiento, fecha_de_ingreso = datos_generales_del_paciente(
        centro
    )
    aspirante = Paciente(tipo_de_paciente, entidad, grado, nombre, sexo, fecha_de_nacimiento, direccion, ci, fecha_de_ingreso)
    centro.guardar_pacientes_en_db(aspirante)
    print(f"\nSe ha añadido a: {aspirante}")


def ingresar_paciente_anual(nombre, centro: Hospital):
    tipo_de_paciente = pedir_tipo_de_paciente()
    entidad, grado, sexo, direccion, ci, fecha_de_nacimiento, fecha_de_ingreso = datos_generales_del_paciente(
        centro
    )
    historia = pedir_historia_clinica(centro)
    anual = Paciente(
       tipo_de_paciente, entidad, grado, nombre, sexo, fecha_de_nacimiento, direccion, ci, fecha_de_ingreso, historia
    )
    centro.guardar_pacientes_en_db(anual)
    print(f"\nSe ha añadido a: {anual}")


def ingresar_paciente(nombre, centro: Hospital):
    menu_agregar_paciente()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        ingresar_paciente_aspirante(nombre, centro)
        return True
    elif opcion == 2:
        ingresar_paciente_anual(nombre, centro)
        return True
    else:
        return False


def mostrar_lista_de_pacientes(centro):
    ok, pacientes = busqueda_de_pacientes_por_nombre(centro)
    if ok:
        mostrar_la_verdadera_lista_de_pacientes(pacientes)
        return True
    else:
        print(pacientes)
        return False


def gestionar_busqueda_de_pacientes(centro: Hospital):
    if not centro.comprobar_si_hay_datos_en_la_bd_pacientes():
        print("\nNo existe registro de pacientes")
        return False
    else:
        menu_busqueda_de_pacientes()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4])
        if opcion == 1:
            mostrar_lista_de_pacientes(centro)
            return True
        elif opcion == 2:
            buscar_paciente_por_ci(centro)
            return True
        elif opcion == 3:
            buscar_paciente_por_historia_clinica(centro)
            return True
        else:
            return False


def gestionar_mostrar_pacientes(centro: Hospital):
    if centro.comprobar_si_hay_datos_en_la_bd_pacientes():
        menu_mostrar_pacientes()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5])
        if opcion == 1:
            campo = "nombre"
            centro.mostrar_pacientes_ordenados(campo)
            return True
        elif opcion == 2:
            campo = "especialidad"
            centro.mostrar_pacientes_ordenados(campo)
            return True
        elif opcion == 3:
            campo = "fecha_de_nacimiento"
            centro.mostrar_pacientes_ordenados(campo)
        elif opcion == 4:
            campo = "historia"
            centro.mostrar_pacientes_ordenados(campo)
        else:
            return False
    else:
        print("\nAún no se han añadido pacientes")
        return False


def gestionar_mostrar_especialistas(centro: Hospital):
    if centro.lista_medicos != []:
        menu_mostrar_especialistas()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        if opcion == 1:
            centro.mostrar_medicos_ordenados_por_nombre()
            return True
        elif opcion == 2:
            centro.mostrar_medicos_ordenados_por_especialidad()
            return True
        else:
            return False
    else:
        print("\nNo se han registrado especialistas todavía")
        return False


def editar_nombre(centro: Hospital, paciente):
    nuevo_nombre = pedir_nombre("\nNuevo nombre: ")
    se_modifico_el_nombre = centro.modificar_nombre(paciente, nuevo_nombre)
    if se_modifico_el_nombre:
        print(f"\nEl nombre del paciente ahora es {nuevo_nombre}\n"
        )
        paciente.nombre = nuevo_nombre
        print(paciente)
        return True
    print("\nRegresando al menú principal")
    return False

def editar_historia(centro: Hospital, paciente):
    if "Asp" not in paciente.tipo_de_paciente:
        nueva_historia = pedir_historia_clinica(centro)
        centro.modificar_historia(paciente, nueva_historia)
        print(f"\nLa HC del paciente ahora es {nueva_historia}\n"
        )
        paciente.historia = nueva_historia
        print(paciente)
        return True
    print("\nA este paciente no se le puede asignar un número de HC")
    return False



def editar_ci(centro: Hospital, paciente):
    while True:
        try:
            ci = pedir_ci(centro)
            fecha_de_nacimiento = Paciente.fecha_nacimiento_desde_carne(ci)
            break
        except ValueError:
            print("\nIntroduzca un carné de identidad válido")
    centro.modificar_ci(paciente, ci)
    centro.cursor.execute("UPDATE Pacientes SET fecha_de_nacimiento = ? WHERE id = ?", (fecha_de_nacimiento, paciente.id))
    centro.conexion.commit()
    print(f"\nEl CI del paciente ahora es {ci}\n"
    )
    paciente.carne_de_identidad = ci
    paciente.fecha_de_nacimiento = fecha_de_nacimiento
    print(paciente)
    return True

def editar_direccion(centro: Hospital, paciente):
    nueva_direccion = pedir_texto("\nNueva dirección: ")
    centro.modificar_direccion(paciente, nueva_direccion)
    print(f"\nLa dirección del paciente ahora es: {nueva_direccion}\n"
    )
    paciente.direccion = nueva_direccion
    print(paciente)
    return True


def editar_tropas(centro: Hospital, paciente):
    menu_seleccionar_tipo_de_tropas_modificado()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        grado = seleccionar_grados_terrestres()
    elif opcion == 2:
        grado = seleccionar_grados_armada()
    else:
        return False
    centro.cursor.execute("UPDATE Pacientes SET grado = ? WHERE id = ?", (grado, paciente.id))
    centro.conexion.commit()
    print(f"\nEl grado del paciente ahora es: {grado}")
    paciente.grado = grado
    print(paciente)
    return True

def mostrar_la_verdadera_lista_de_pacientes(pacientes):
    print()
    for i, p in enumerate(pacientes, start=1):
        print(
            f"{i}. {p}"
        )
    return True

def seleccionar_pacientes(pacientes):
    print("\n0. Cancelar")
    opcion = escoger_opcion("\nSeleccionar paciente: ", range(len(pacientes) + 1))
    if opcion == 0:
        return None
    return opcion


def gestionar_editar_pacientes(centro: Hospital):
    ok, pacientes = busqueda_de_pacientes_por_nombre(centro)
    if ok:
        mostrar_la_verdadera_lista_de_pacientes(pacientes)
        opcion = seleccionar_pacientes(pacientes)
        if opcion is not None:
            seleccionado = pacientes[opcion - 1]
            print(f"\nHa seleccionado a {seleccionado}")
            menu_editar_por()
            editar = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8])
            match editar:
                case 1:
                    editar_nombre(centro, seleccionado)
                    return True
                case 2:
                    editar_historia(centro, seleccionado)
                    return True
                case 3:
                    editar_ci(centro, seleccionado)
                    return True
                case 4:
                    editar_direccion(centro, seleccionado)
                    return True
                case 5:
                    editar_tropas(centro, seleccionado)
                    return True
                case 6:
                    editar_tipo_de_paciente(centro, seleccionado)
                    return True
                case 7:
                    editar_entidad(centro, seleccionado)
                    return True
                case 8:
                    return False
        print("\nRegresando al menú principal")
        return False        
    else:
        print(pacientes)
        return False


def gestionar_editar_especialistas(centro: Hospital):
    nombre = pedir_nombre("\nNombre: ")
    especialista = centro.buscar_especialista_por_nombre(nombre)
    if especialista is not None:
        print(f"\n{especialista}")
        menu_editar_por_especialistas()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        match opcion:
            case 1:
                nuevo_nombre = pedir_nombre("\nNuevo nombre: ")
                modificar_generica(
                    centro.modificar_nombre(centro, especialista, nuevo_nombre),
                    "el nombre del especialista",
                    "ese nombre",
                )
                print(especialista)
                return True
            case 2:
                nueva_especialidad = pedir_texto("\nEspecialidad: ")
                modificar_generica(
                    centro.modificar_especialidad_medica(
                        centro, especialista, nueva_especialidad
                    ),
                    "el nombre del especialista",
                    "ese nombre",
                )
                print(especialista)
                return True
            case 3:
                return False
    else:
        print("\nEspecialista no existe")
        return False


def buscar_paciente_por_historia_clinica(centro: Hospital):
    historia_clinica = pedir_numero_historia_clinica()
    paciente_buscado = centro.buscar_paciente_por_historia_clinica(historia_clinica)
    if paciente_buscado is not None:
        print()
        print(paciente_buscado)
        return True
    else:
        print("\nPaciente no existe")
        return False


def buscar_paciente_por_ci(centro: Hospital):
    ci = pedir_ci_sin_validar()
    paciente_buscado = centro.buscar_paciente_por_ci(ci)
    if paciente_buscado:
        print()
        print(paciente_buscado)
        return True
    else:
        print("\nPaciente no existe")
        return False


def busqueda_de_pacientes_por_nombre(centro: Hospital):
    nombre = pedir_nombre("\nNombre del paciente: ")
    pacientes = centro.buscar_paciente_por_nombre(nombre)
    if pacientes != []:
        return True, pacientes
    else:
        return False, "\nNo existen pacientes con ese nombre"


def busqueda_de_especialistas_por_nombre(centro: Hospital):
    nombre = pedir_nombre("\nNombre del especialista: ")
    especialista = centro.buscar_especialista_por_nombre(nombre)
    if especialista:
        print()
        print(especialista)
        return True
    else:
        print("\nEl especialista no existe")
        return False


def busqueda_de_especialistas_por_especialidad(centro: Hospital):
    especialidad = pedir_texto("\nEspecialidad: ")
    especialista = centro.buscar_especialista_por_especialidad(especialidad)
    if especialista:
        print()
        print(especialista)
        return True
    else:
        print("\nEl especialista no existe")
        return False


def mostrar_resumen(centro: Hospital):
    if len(centro.lista_pacientes) > 0 or len(centro.lista_medicos) > 0:
        centro.mostrar_resumen()
    else:
        print("\nNo se ha guardado ningún dato todavía")


def eliminar_paciente(centro: Hospital):
    if not centro.lista_pacientes:
        print("\nAún no ha registrado ningún paciente")
        return False
    else:
        nombre = pedir_nombre("\nNombre del paciente: ")
        paciente = centro.buscar_paciente_por_nombre(nombre)
        if paciente is not None:
            retorno = confirmacion_borrar(
                "\n¿Está seguro que desea eliminar el paciente (s/n)?: "
            )
            eliminado = centro.eliminar_paciente_por_nombre(paciente, retorno, centro)
            if eliminado:
                print(f"\nSe ha eliminado el paciente {paciente.nombre}")
                return True
            else:
                print("\nRegresando al menú principal")
                return False
        print("\nPaciente no existe")
        return False


def eliminar_especialista(centro: Hospital):
    if not centro.lista_medicos:
        print("\nAún no ha registrado ningún especialista")
        return False
    else:
        nombre = pedir_nombre("\nNombre del especialista: ")
        especialista = centro.buscar_especialista_por_nombre(nombre)
        if especialista is not None:
            print(f"\n{especialista}")
            retorno = confirmacion_borrar(
                f"\n¿Está seguro que desea eliminar el especialista {especialista.nombre} (s/n)?: "
            )
            eliminado = centro.eliminar_especialista_por_nombre(
                especialista, retorno, centro
            )
            if eliminado:
                print(f"\nSe ha eliminado el especialista {especialista.nombre}")
                return True
            else:
                print("\nRegresando al menú principal")
                return False
        print("\nEspecialista no existe")
        return False


def eliminar_todos_los_pacientes(centro: Hospital):
    if not centro.lista_pacientes:
        print("\nAún no ha guardado ningún paciente")
        return False
    else:
        retorno = confirmacion_borrar(
            "\n¿Está seguro que desea eliminar TODOS los pacientes (s/n)?: "
        )
        eliminado = centro.eliminar_pacientes(retorno, centro)
        if eliminado:
            print("\nSe han eliminado todos los pacientes")
            return True
        else:
            print("\nRegresando al menú principal")
            return False


def gestionar_eliminar_pacientes(centro):
    menu_eliminar()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        eliminar_paciente(centro)
        return True
    elif opcion == 2:
        eliminar_todos_los_pacientes(centro)
        return True
    else:
        return False


def gestionar_eliminar_especialista(centro):
    eliminar_especialista(centro)
    return True


def gestionar_busqueda_de_especialistas(centro: Hospital):
    if not centro.lista_medicos:
        print("\nNo existe registro de médicos")
        return False
    else:
        menu_busqueda_de_especialistas()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        if opcion == 1:
            busqueda_de_especialistas_por_nombre(centro)
            return True
        elif opcion == 2:
            busqueda_de_especialistas_por_especialidad(centro)
            return True
        else:
            return False


def editar_tipo_de_paciente(centro: Hospital, paciente):
    if "Asp" in paciente.tipo_de_paciente:
        print("\nNo es posible editar la especialidad a este tipo de paciente (Asp.)")
        return False
    menu_tipo_de_paciente()
    opciones = {
        1: "PC.",
        2: "PH.",
        3: "PT.",
        4: "Buzo.",
        5: "N/C.",
        6: "TMA.",
        7: "CTA.",
        8: "Nav.",
        9: "P_DRON.",
        10: "P/B.",
        11: "PGM.",
        12: "Seg. V.",
        13: "Sec.",
        14: "Aeromoza.",
        15: "Sobrecg.",
    }
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])
    nueva_especialidad = opciones[opcion]
    centro.cursor.execute("UPDATE Pacientes SET tipo_de_paciente = ? WHERE id = ?", (nueva_especialidad, paciente.id))
    centro.conexion.commit()
    paciente.tipo_de_paciente  = nueva_especialidad
    print(f"\nSe ha cambiado la especialidad de {paciente.nombre}, ahora es '{nueva_especialidad}'\n")
    print(paciente)


def modulo_pacientes(centro: Hospital):
    menu_inicial_pacientes()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
    match opcion:
        case 1:
            gestionar_ingresar_paciente(centro)
            return True
        case 2:
            gestionar_busqueda_de_pacientes(centro)
            return True
        case 3:
            gestionar_mostrar_pacientes(centro)
            return True
        case 4:
            gestionar_editar_pacientes(centro)
            return True
        case 5:
            gestionar_eliminar_pacientes(centro)
            return True
        case 6:
            return False


def modulo_especialistas(centro):
    menu_inicial_especialistas()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
    match opcion:
        case 1:
            gestionar_añadir_especialista(centro)
            return True
        case 2:
            gestionar_busqueda_de_especialistas(centro)
            return True
        case 3:
            gestionar_mostrar_especialistas(centro)
            return True
        case 4:
            gestionar_editar_especialistas(centro)
            return True
        case 5:
            gestionar_eliminar_especialista(centro)
            return True
        case 6:
            return False


def exportar_datos_medicos(centro):
    try:
        if centro.lista_medicos:
            exportar_datos_especialistas(centro)
            return True
        else:
            print("\nNo se ha añadido ningún especialista. Añada uno primero.")
            return False
    except PermissionError:
        print(
            "\nNo es posible guardar porque otra aplicación tiene abierto el programa. Ciérrelo e intente de nuevo."
        )
        return False


def exportar_datos_de_pacientes(centro):
    try:
        if centro.lista_pacientes:
            exportar_datos_pacientes(centro)
            return True
        else:
            print("\nNo se ha añadido ningún paciente. Añada uno primero.")
            return False
    except PermissionError:
        print(
            "\nNo es posible guardar porque otra aplicación tiene abierto el programa. Ciérrelo e intente de nuevo."
        )
        return False


def exportar_datos(centro):
    exportar_datos_medicos(centro)
    exportar_datos_de_pacientes(centro)
    return True


def confirmar_añadir_nombre_repetido(nombre):
    print(f"\nEl nombre '{nombre}' ya existe en la base de datos.")
    while True:
        opcion = input("\n¿Está seguro de que se trata de un paciente distinto? (s/n): ")
        if opcion in ("s", "S"):
            return True
        elif opcion in ("n", "N"):
            return False
        else:
            print("\nNo válido\n")
            
            