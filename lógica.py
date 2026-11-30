import time

from clases import *
from menus import menu_agregar_paciente, menu_seleccionar_tipo_de_tropas, menu_grados_armada, menu_grados_terrestres
from persistencia import guardar_datos
from utilidades import pedir_sexo, pedir_texto, pedir_edad, escoger_opcion


def validar_especialidad_medica(nombre_del_medico):
    especialidad = validar_nombre(f"Introducir especialidad de {nombre_del_medico}: ")
    return especialidad


def mostrar_relacion_de_medicos(hospital_actual: Hospital):
    lista_de_medicos = hospital_actual.lista_medicos
    if not lista_de_medicos:
        print("\nNo se han ingresado médicos todavía")
        return None
    else:
        return hospital_actual.lista_medicos


def contratar_medico(lista_de_hospitales, hospital_actual: Hospital):
    nombre_del_medico = hospital_actual.validar_medico()
    edad = pedir_edad("Edad: ")
    especialidad = validar_especialidad_medica(nombre_del_medico)
    medico1 = Medico(nombre_del_medico, edad, especialidad)
    hospital_actual.añadir_medico(medico1)
    guardar_datos(lista_de_hospitales)
    print(f"\nSe ha contratado al {medico1}")

def datos_generales_del_paciente(centro):
    menu_seleccionar_tipo_de_tropas()
    opcion = escoger_opcion("Opción: ", [1,2,3])
    if opcion == 1:
        menu_grados_terrestres()
        opcion = escoger_opcion("Opción: ", [1,2,3,4,5,6,7,8,9,10])
        if opcion == 1:
            grado = "Cor."
            return grado
        elif opcion == 2:
            grado = "Tte Cor."
            return grado
        elif opcion == 3:
            grado = "May."
            return grado
        elif opcion == 4:
            grado = "Cap."
            return grado
        elif opcion == 5:
            grado = "1er Tte."
            return grado
        elif opcion == 6:
            grado = "Tte."
            return grado
        elif opcion == 7:
            grado = "Sub Tte."
            return grado
        elif opcion == 8:
            grado = "SO."
            return grado
        elif opcion == 9:
            grado = "Comb."
            return grado
        elif opcion == 10:
            grado = "Sold."
            return grado
        
    elif opcion == 2:
        menu_grados_armada()
        opcion = escoger_opcion("Opción: ", [1,2,3,4,5,6,7,8])
        if opcion == 1:
            grado = "Cap Navío."
            return grado
        elif opcion == 2:
            grado = "Cap Frag."
            return grado
        elif opcion == 3:
            grado = "Cap Corb."
            return grado
        elif opcion == 4:
            grado = "Tte Navío."
            return grado
        elif opcion == 5:
            grado = "Tte Frag."
            return grado
        elif opcion == 6:
            grado = "Tte Corb."
            return grado
        elif opcion == 7:
            grado = "Alférez."
            return grado
        elif opcion == 8:
            grado = "Marinero"
            return grado
    
        
        
        
    nombre = centro.validar_paciente()
    sexo = pedir_sexo()
    edad = pedir_edad(f"Introducir edad de {nombre}: ")
    entidad = pedir_texto("Entidad: ")
    return grado, nombre, sexo,edad, entidad
    
def gestionar_ingresar_paciente(centro: Hospital):
    menu_agregar_paciente()
    opcion = escoger_opcion("Opción: ", [1, 2, 3])
    if opcion == 1:
        grado, nombre, sexo,edad, entidad = datos_generales_del_paciente(centro)
        aspirante = Asp(grado, nombre, sexo, edad, entidad )
        centro.añadir_paciente(aspirante)
        guardar_datos()
        print(
                f"\nSe ha añadido al paciente: {aspirante.grado_militar} {aspirante.nombre}, {aspirante.edad} años, sexo {aspirante.sexo}, entidad: {aspirante.entidad}"
            )


    
    
    
def mostrar_resumen(hospital_actual: Hospital):
    if len(hospital_actual.lista_personas) > 0:
        hospital_actual.mostrar_resumen()
    else:
        print("\nNo se ha guardado ningún dato todavía")


def case2(hospital_actual: Hospital, lista_de_hospitales):
    lista_medicos = hospital_actual.extraer_medicos_de_lista_personas()
    if not lista_medicos:
        print("\nDebe contratar al menos un médico primero")
        return
    else:
        ingresar_paciente(hospital_actual, lista_de_hospitales)


def mostrar_relacion_de_pacientes(hospital_actual: Hospital):
    lista_de_pacientes = hospital_actual.extraer_pacientes_de_lista_personas()
    if len(lista_de_pacientes) > 0:
        hospital_actual.lista_de_pacientes()
    else:
        print("\nNo se ha internado ningún paciente aún")


def case1_menu_inicial(lista_de_hospitales: list[Hospital]):
    nombre_del_hospital, bandera = introducir_nombre_hospital(
        lista_de_hospitales,
        "\nAñadir institución hospitalaria o presione 'S' para salir: ",
    )
    if bandera:
        case1(nombre_del_hospital, lista_de_hospitales)
        guardar_datos(lista_de_hospitales)
