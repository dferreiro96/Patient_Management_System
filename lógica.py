
from clases import (
    NC,
    P_DRON,
    PB,
    PC,
    PGM,
    PH,
    PT,
    TMA,
    Asp,
    Buzo,
    Hospital,
    Medico,
    Nav,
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
    menu_mostrar_especialistas,
    menu_mostrar_pacientes,
    menu_seleccionar_tipo_de_tropas,
    menu_seleccionar_tipo_de_tropas_modificado,
    menu_tipo_de_paciente,
)
from persistencia import guardar_datos
from utilidades import (
    confirmacion_borrar,
    escoger_opcion,
    modificar_generica,
    pedir_edad,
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
        if any(historia == p.historia for p in centro.lista_pacientes):
            print("Ya existe un paciente registrado con esa HC")
            continue
        return historia


def pedir_ci(centro: Hospital):
    while True:
        try:
            ci = int(input("\nCarné de identidad: "))
        except ValueError:
            print("No válido")
            continue
        if ci < 100000 or ci > 99999999999:
            print("No válido")
            continue
        if any(ci == p.carne_de_identidad for p in centro.lista_pacientes):
            print("Ya existe un paciente registrado con ese carné de identidad")
            continue
        return ci


def validar_especialidad_medica(nombre_del_medico):
    especialidad = validar_nombre(f"Introducir especialidad de {nombre_del_medico}: ")
    return especialidad


def gestionar_añadir_especialista(centro: Hospital):
    nombre_del_medico = centro.validar_medico()
    especialidad = validar_especialidad_medica(nombre_del_medico)
    medico = Medico(nombre_del_medico, especialidad)
    centro.añadir_medico(medico)
    guardar_datos(centro)
    print(f"\nSe ha contratado a {medico}")


def mostrar_relacion_de_medicos(hospital_actual: Hospital):
    lista_de_medicos = hospital_actual.lista_medicos
    if not lista_de_medicos:
        print("\nNo se han ingresado médicos todavía")
        return None
    else:
        return hospital_actual.lista_medicos


def datos_generales_del_paciente(nombre, centro):
    menu_escoger_sexo()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        sexo = "M"
    elif opcion == 2:
        sexo = "F"
    else:
        return
    menu_seleccionar_tipo_de_tropas()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4])
    if opcion == 1:
        grado = seleccionar_grados_terrestres()
    elif opcion == 2:
        grado = seleccionar_grados_armada()
    elif opcion == 3:
        grado = "Civil"
    else:
        return
    edad = pedir_edad(f"\nIntroducir edad de {nombre}: ")
    ci = pedir_ci(centro)
    direccion = pedir_texto("\nDirección: ")
    entidad = pedir_texto("\nEntidad: ")
    return sexo, grado, edad, ci, direccion, entidad  # type: ignore


def seleccionar_grados_terrestres():
    menu_grados_terrestres()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    if opcion == 1:
        grado = "Cor."
    elif opcion == 2:
        grado = "Tte Cor."
    elif opcion == 3:
        grado = "May."
    elif opcion == 4:
        grado = "Cap."
    elif opcion == 5:
        grado = "1er Tte."
    elif opcion == 6:
        grado = "Tte."
    elif opcion == 7:
        grado = "Sub Tte."
    elif opcion == 8:
        grado = "SO."
    elif opcion == 9:
        grado = "Comb."
    else:
        grado = "Sold."
    return grado


def seleccionar_grados_armada():
    menu_grados_armada()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8])
    if opcion == 1:
        grado = "Cap Navío."
    elif opcion == 2:
        grado = "Cap Frag."
    elif opcion == 3:
        grado = "Cap Corb."
    elif opcion == 4:
        grado = "Tte Navío."
    elif opcion == 5:
        grado = "Tte Frag."
    elif opcion == 6:
        grado = "Tte Corb."
    elif opcion == 7:
        grado = "Alférez."
    else:
        grado = "Marinero"
    return grado


def gestionar_ingresar_paciente(centro: Hospital):
    nombre = centro.validar_paciente()
    menu_agregar_paciente()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        sexo, grado, edad, ci, direccion, entidad = datos_generales_del_paciente(nombre, centro)  # type: ignore
        aspirante = Asp(grado, nombre, sexo, edad, ci, direccion, entidad)
        centro.añadir_paciente(aspirante)
        guardar_datos(centro)
        print(
            f"\nSe ha añadido al paciente: {aspirante.grado_militar} {aspirante.nombre}, {aspirante.edad} años, sexo {aspirante.sexo}, entidad: {aspirante.entidad}"
        )
    elif opcion == 2:
        sexo, grado, edad, ci, direccion, entidad = datos_generales_del_paciente(nombre, centro)  # type: ignore
        historia = pedir_historia_clinica(centro)
        menu_tipo_de_paciente()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        if opcion == 1:
            anual = PC(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 2:
            anual = PH(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 3:
            anual = PT(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 4:
            anual = Buzo(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 5:
            anual = NC(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 6:
            anual = TMA(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 7:
            anual = Nav(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 8:
            anual = P_DRON(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        elif opcion == 9:
            anual = PB(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        else:
            anual = PGM(grado, nombre, sexo, edad, ci, direccion, entidad, historia)
        centro.añadir_paciente(anual)
        guardar_datos(centro)
        print(
            f"\nSe ha añadido al paciente: {anual.grado_militar} {anual.nombre}, {anual.edad} años, sexo {anual.sexo}, entidad: {anual.entidad}, historia clínica: {anual.historia}"
        )


def gestionar_busqueda_de_pacientes(centro: Hospital):
    if not centro.lista_pacientes:
        print("\nNo existe registro de pacientes")
    else:
        menu_busqueda_de_pacientes()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        if opcion == 1:
            busqueda_de_pacientes_por_nombre(centro)
        elif opcion == 2:
            buscar_paciente_por_historia_clinica(centro)
        else:
            return


def gestionar_mostrar_pacientes(centro: Hospital):
    if centro.lista_pacientes != []:
        menu_mostrar_pacientes()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        if opcion == 1:
            centro.mostrar_pacientes_ordenados_por_nombre()
        elif opcion == 2:
            centro.mostrar_pacientes_ordenados_por_especialidad()
        else:
            return
    else:
        print("\nAún no se han añadido pacientes")


def gestionar_mostrar_especialistas(centro: Hospital):
    if centro.lista_medicos != []:
        menu_mostrar_especialistas()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        if opcion == 1:
            centro.mostrar_medicos_ordenados_por_nombre()
        elif opcion == 2:
            centro.mostrar_medicos_ordenados_por_especialidad()
        else:
            return
    else:
        print("\nNo se han registrado especialistas todavía")


def gestionar_editar_pacientes(centro: Hospital):
    nombre = pedir_nombre()
    paciente = centro.buscar_paciente_por_nombre(nombre)
    if paciente is not None:
        if paciente.devolver_tipo() is not Asp:
            menu_editar_por()
            opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
            match opcion:
                case 1:
                    nuevo_nombre = pedir_nombre()
                    modificar_generica(
                        centro.modificar_nombre(centro, paciente, nuevo_nombre),
                        "el nombre del paciente",
                        "ese nombre",
                    )
                    return True
                case 2:
                    nueva_historia = pedir_historia_clinica(centro)
                    modificar_generica(
                        centro.modificar_historia(centro, paciente, nueva_historia),
                        "el número de historia clínica",
                        "ese número de historia clínica",
                    )
                    return True
                case 3:
                    nuevo_ci = pedir_ci(centro)
                    modificar_generica(
                        centro.modificar_ci(centro, paciente, nuevo_ci),
                        "el número de identidad",
                        "ese número de identidad",
                    )
                    return True
                case 4:
                    menu_seleccionar_tipo_de_tropas_modificado()
                    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
                    if opcion == 1:
                        grado = seleccionar_grados_terrestres()
                    elif opcion == 2:
                        grado = seleccionar_grados_armada()
                    else:
                        return
                    modificar_generica(
                        centro.modificar_grado(centro, paciente, grado),
                        "el grado militar",
                        "ese grado militar",
                    )
                    return True
                case 5:
                    pass
                case 6:
                    return
        else:
            menu_editar_por()
            opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
            match opcion:
                case 1:
                    nuevo_nombre = pedir_nombre()
                    modificar_generica(
                        centro.modificar_nombre(centro, paciente, nuevo_nombre),
                        "el nombre del paciente",
                        "ese nombre",
                    )
                    return True
                case 2:
                    nueva_historia = pedir_historia_clinica(centro)
                    modificar_generica(
                        centro.modificar_historia(centro, paciente, nueva_historia),
                        "el número de historia clínica",
                        "ese número de historia clínica",
                    )
                    return True
                case 3:
                    nuevo_ci = pedir_ci(centro)
                    modificar_generica(
                        centro.modificar_ci(centro, paciente, nuevo_ci),
                        "el número de identidad",
                        "ese número de identidad",
                    )
                    return True
                case 4:
                    menu_seleccionar_tipo_de_tropas_modificado()
                    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
                    if opcion == 1:
                        grado = seleccionar_grados_terrestres()
                    elif opcion == 2:
                        grado = seleccionar_grados_armada()
                    else:
                        return
                    modificar_generica(
                        centro.modificar_grado(centro, paciente, grado),
                        "el grado militar",
                        "ese grado militar",
                    )
                    return True
                case 5:
                    pass
                case 6:
                    return
    elif paciente is not None and paciente.devolver_tipo() is Asp:
        menu_editar_por()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
        match opcion:
            case 1:
                nuevo_nombre = pedir_nombre()
                modificar_generica(
                    centro.modificar_nombre(centro, paciente, nuevo_nombre),
                    "el nombre del paciente",
                    "ese nombre",
                )
                return True
            case 2:
                nueva_historia = pedir_historia_clinica(centro)
                modificar_generica(
                    centro.modificar_historia(centro, paciente, nueva_historia),
                    "el número de historia clínica",
                    "ese número de historia clínica",
                )
                return True
            case 3:
                nuevo_ci = pedir_ci(centro)
                modificar_generica(
                    centro.modificar_ci(centro, paciente, nuevo_ci),
                    "el número de identidad",
                    "ese número de identidad",
                )
                return True
            case 4:
                menu_seleccionar_tipo_de_tropas_modificado()
                opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
                if opcion == 1:
                    grado = seleccionar_grados_terrestres()
                elif opcion == 2:
                    grado = seleccionar_grados_armada()
                else:
                    return
                modificar_generica(
                    centro.modificar_grado(centro, paciente, grado),
                    "el grado militar",
                    "ese grado militar",
                )
                return True
            case 5:
                pass
            case 6:
                return
    else:
        print("\nPaciente no existe")
        return False


def gestionar_editar_especialistas(centro: Hospital):
    nombre = pedir_nombre()
    especialista = centro.buscar_especialista_por_nombre(nombre)
    if especialista is not None:
        menu_editar_por_especialistas()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        match opcion:
            case 1:
                nuevo_nombre = pedir_nombre()
                modificar_generica(
                    centro.modificar_nombre(centro, especialista, nuevo_nombre),
                    "el nombre del especialista",
                    "ese nombre",
                )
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
                return True
            case 3:
                return True
    else:
        print("\nPaciente no existe")
        return False


def buscar_paciente_por_historia_clinica(centro: Hospital):
    historia_clinica = pedir_numero_historia_clinica()
    paciente_buscado = centro.buscar_paciente_por_historia_clinica(historia_clinica)
    if paciente_buscado:
        print(paciente_buscado)
    else:
        print("\nPaciente no existe")


def busqueda_de_pacientes_por_nombre(centro: Hospital):
    nombre = pedir_nombre()
    paciente = centro.buscar_paciente_por_nombre(nombre)
    if paciente:
        print(paciente)
    else:
        print("\nEl paciente no existe")


def busqueda_de_especialistas_por_nombre(centro: Hospital):
    nombre = pedir_nombre()
    especialista = centro.buscar_especialista_por_nombre(nombre)
    if especialista:
        print(especialista)
    else:
        print("\nEl especialista no existe")


def busqueda_de_especialistas_por_especialidad(centro: Hospital):
    especialidad = pedir_texto("\nEspecialidad: ")
    especialista = centro.buscar_especialista_por_especialidad(especialidad)
    if especialista:
        print(especialista)
    else:
        print("\nEl especialista no existe")


def mostrar_resumen(centro: Hospital):
    if len(centro.lista_pacientes) > 0 or len(centro.lista_medicos) > 0:
        centro.mostrar_resumen()
    else:
        print("\nNo se ha guardado ningún dato todavía")


def eliminar_paciente(centro: Hospital):
    if not centro.lista_pacientes:
        print("\nAún no ha registrado ningún paciente")
    else:
        nombre = pedir_nombre()
        paciente = centro.buscar_paciente_por_nombre(nombre)
        if paciente is not None:
            retorno = confirmacion_borrar(
                "\n¿Está seguro que desea eliminar el paciente (s/n)?: "
            )
            eliminado = centro.eliminar_paciente_por_nombre(paciente, retorno, centro)
            if eliminado:
                print(f"\nSe ha eliminado el paciente {paciente.nombre}")
                return
            else:
                print("\nRegresando al menú principal")
                return
        print("\nPaciente no existe")


def eliminar_especialista(centro: Hospital):
    if not centro.lista_medicos:
        print("\nAún no ha registrado ningún especialista")
    else:
        nombre = pedir_nombre()
        especialista = centro.buscar_especialista_por_nombre(nombre)
        if especialista is not None:
            retorno = confirmacion_borrar(
                f"\n¿Está seguro que desea eliminar el especialista {especialista.nombre} (s/n)?: "
            )
            eliminado = centro.eliminar_especialista_por_nombre(
                especialista, retorno, centro
            )
            if eliminado:
                print(f"\nSe ha eliminado el especialista {especialista.nombre}")
                return
            else:
                print("\nRegresando al menú principal")
                return
        print("\nEspecialista no existe")


def eliminar_todos_los_pacientes(centro: Hospital):
    if not centro.lista_pacientes:
        print("\nAún no ha guardado ningún paciente")
    else:
        retorno = confirmacion_borrar(
            "\n¿Está seguro que desea eliminar TODOS los pacientes (s/n)?: "
        )
        eliminado = centro.eliminar_pacientes(retorno, centro)
        if eliminado:
            print("\nSe han eliminado todos los pacientes")
        else:
            print("\nRegresando al menú principal")


def gestionar_eliminar_pacientes(centro):
    menu_eliminar()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        eliminar_paciente(centro)
    elif opcion == 2:
        eliminar_todos_los_pacientes(centro)
    else:
        return


def gestionar_eliminar_especialista(centro):
    eliminar_especialista(centro)
    return True


def gestionar_busqueda_de_especialistas(centro: Hospital):
    if not centro.lista_medicos:
        print("\nNo existe registro de médicos")
    else:
        menu_busqueda_de_especialistas()
        opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
        if opcion == 1:
            busqueda_de_especialistas_por_nombre(centro)
        elif opcion == 2:
            busqueda_de_especialistas_por_especialidad(centro)
        else:
            return
