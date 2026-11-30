import csv
import json
import shutil
from clases import  NC, P_DRON,    PB,    PC,    PGM,    PH,    PT,    TMA,    Asp,    Buzo,    Hospital,    Medico,    Nav


def guardar_datos(centro: Hospital):
    datos = convertir_a_diccionario(centro)
    with open("Datos_hospital.json", "w", encoding="utf-8-sig") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)

def convertir_a_diccionario(centro: Hospital):
    datos_para_json = []
    lista_unificada = centro.lista_pacientes + centro.lista_medicos
    for persona in lista_unificada:
        diccionario_personas = persona.__dict__.copy()
        diccionario_personas["Tipo"] = persona.devolver_tipo()
        datos_para_json.append(diccionario_personas)
    return datos_para_json




def exportar_datos(lista_de_hospitales: list):
    nombre_del_archivo = "Reporte_Global.csv"
    with open(nombre_del_archivo, mode="w", encoding="utf-8", newline="") as archivo:
        columnas = [
            "Hospital",
            "Clase",
            "Nombre",
            "Edad",
            "Especialidad/Afección",
            "Médico Asignado",
        ]
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()

        for hospital in lista_de_hospitales:
            for persona in hospital.lista_personas:
                if isinstance(persona, Medico):
                    especialidad_afeccion = persona.especialidad
                    medico_asignado = "-"
                else:
                    especialidad_afeccion = persona.enfermedad
                    medico_asignado = (
                        persona.medico_asignado.nombre
                        if persona.medico_asignado
                        else "Ninguno"
                    )

                escritor.writerow(
                    {
                        "Hospital": hospital.nombre,
                        "Clase": persona.devolver_tipo(),
                        "Nombre": persona.nombre,
                        "Edad": persona.edad,
                        "Especialidad/Afección": especialidad_afeccion,
                        "Médico Asignado": medico_asignado,
                    }
                )

        print(
            f"\nSe han exportado los datos correctamente al archivo llamado: {nombre_del_archivo}"
        )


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
