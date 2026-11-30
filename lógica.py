import shutil
import json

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
    menu_busqueda_de_pacientes,
    menu_escoger_sexo,
    menu_grados_armada,
    menu_grados_terrestres,
    menu_mostrar_especialistas,
    menu_mostrar_pacientes,
    menu_seleccionar_tipo_de_tropas,
    menu_tipo_de_paciente,
)
from utilidades import (
    escoger_opcion,
    pedir_edad,
    pedir_nombre,
    pedir_numero_historia_clinica,
    pedir_texto,
    validar_nombre,
)
from persistencia import guardar_datos

def pedir_historia_clinica(centro:Hospital):
    while True:
        try:
            historia = int(input("\nHistoria clínica: "))
        except ValueError:
            print("No válido")
            continue
        if historia < 0 or historia > 100000:
            print("No válido")
            continue
        if any (historia == p.historia for p in centro.lista_pacientes):
            print("Ya existe un paciente registrado con esa HC")
            continue
        return historia
    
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



def datos_generales_del_paciente(nombre):
    menu_seleccionar_tipo_de_tropas()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4])
    if opcion == 1:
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
        elif opcion == 10:
            grado = "Sold."

    elif opcion == 2:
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
        elif opcion == 8:
            grado = "Marinero"
    elif opcion == 3:
        grado = "Civil"
    else:
        return
    menu_escoger_sexo()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        sexo = "M"
    elif opcion == 2:
        sexo = "F"
    else:
        return
    edad = pedir_edad(f"\nIntroducir edad de {nombre}: ")
    entidad = pedir_texto("\nEntidad: ")
    return grado, sexo, edad, entidad # type: ignore


def gestionar_ingresar_paciente(centro: Hospital):
    nombre = centro.validar_paciente()
    menu_agregar_paciente()
    opcion = escoger_opcion("\nOpción: ", [1, 2, 3])
    if opcion == 1:
        grado, sexo, edad, entidad = datos_generales_del_paciente(nombre) # type: ignore
        aspirante = Asp(grado, nombre, sexo, edad, entidad)
        centro.añadir_paciente(aspirante)
        guardar_datos(centro)
        print(
            f"\nSe ha añadido al paciente: {aspirante.grado_militar} {aspirante.nombre}, {aspirante.edad} años, sexo {aspirante.sexo}, entidad: {aspirante.entidad}"
        )
    elif opcion == 2:
        grado, sexo, edad, entidad = datos_generales_del_paciente(nombre) # type: ignore
        historia = pedir_historia_clinica(centro)
        menu_tipo_de_paciente()
        opcion = escoger_opcion("\nOpción: ", [1,2,3,4,5,6,7,8,9,10])
        if opcion == 1:
            anual = PC(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 2:
            anual = PH(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 3:
            anual = PT(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 4:
            anual = Buzo(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 5:
            anual = NC(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 6:
            anual = TMA(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 7:
            anual = Nav(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 8:
            anual = P_DRON(grado, nombre, sexo, edad, entidad, historia)
        elif opcion == 9:
            anual = PB(grado, nombre, sexo, edad, entidad, historia)
        else:
            anual = PGM(grado, nombre, sexo, edad, entidad, historia)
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
        opcion = escoger_opcion("\nOpción: ", [1,2,3])
        if opcion == 1:
            busqueda_de_pacientes_por_nombre(centro)
        elif opcion == 2:
            buscar_paciente_por_historia_clinica(centro)
        else:
            return
        
        
def gestionar_mostrar_pacientes(centro: Hospital):
    if centro.lista_pacientes != []:
        menu_mostrar_pacientes()
        opcion = escoger_opcion("\nOpción: ", [1,2,3])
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
        opcion = escoger_opcion("\nOpción: ", [1,2,3])
        if opcion == 1:
            centro.mostrar_medicos_ordenados_por_nombre()  
        elif opcion == 2:
            centro.mostrar_medicos_ordenados_por_especialidad()
        else:
            return
    else:
        print("\nNo se han registrado especialistas todavía")



def buscar_paciente_por_historia_clinica(centro: Hospital):
    historia_clinica = pedir_numero_historia_clinica()
    paciente_buscado = centro.buscar_paciente_por_historia_clinica(historia_clinica)
    if paciente_buscado:
        print(paciente_buscado)
    else:
        print("\nPaciente no existe")


   
def busqueda_de_pacientes_por_nombre(centro: Hospital):
    nombre = pedir_nombre()
    paciente = centro.comprobar_si_un_paciente_existe(nombre)
    if paciente:
        print(paciente)
    else:
        print("\nEl paciente no existe")
        
def mostrar_resumen(centro: Hospital):
    if len(centro.lista_pacientes) > 0 or len(centro.lista_medicos) > 0:
        centro.mostrar_resumen()
    else:
        print("\nNo se ha guardado ningún dato todavía")


def descargar_datos():
    lista_medicos = []
    lista_pacientes = []
    try:
        with open("Datos_hospital.json", "r", encoding="utf-8-sig") as archivo:
            
            datos_descargados = json.load(archivo)
            for d in datos_descargados:
                if d["Tipo"] == "Medico":
                    medico = Medico(d["nombre"], d["especialidad"])
                    lista_medicos.append(medico)
                elif d["Tipo"] == "Asp":
                    aspirante = Asp(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"] )
                    lista_pacientes.append(aspirante)
                elif d["Tipo"] == "PGM":
                    anual = PGM(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "PC":
                    anual = PC(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "PH":
                    anual = PH(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "PT":
                    anual = PT(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "NC":
                    anual = NC(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "Buzo":
                    anual = Buzo(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "PB":
                    anual = PB(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "Nav":
                    anual = Nav(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                elif d["Tipo"] == "TMA":
                    anual = TMA(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                else:
                    anual = P_DRON(d["grado"], d["nombre"], d["sexo"], d["edad"], d["entidad"], d["historia"])
                    lista_pacientes.append(anual)
                    
            return lista_pacientes, lista_medicos    
            
    except FileNotFoundError:
        print("\nNo existen datos previos. Se creará una nueva base de datos")
        return lista_pacientes, lista_medicos
    
    except ValueError, TypeError, KeyError:
        print("\nDatos corruptos. Se creará una nueva base de datos\n")
        shutil.copy("Datos.json", "Datos.back")
        print(
            "\nLos datos están corruptos. Se guardó una copia de seguridad en Datos.back"
        )
        return lista_pacientes, lista_medicos

