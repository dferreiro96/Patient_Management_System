import csv
import json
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


