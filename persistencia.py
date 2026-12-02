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




def exportar_datos_pacientes(centro: Hospital):
    
    nombre_del_archivo = "Reporte_Pacientes.csv"
    with open(nombre_del_archivo, mode="w", encoding="utf-8", newline="") as archivo:
        columnas = [
            "Centro",
            "Especialidad",
            "Grado Militar",
            "Nombre",
            "Sexo",
            "Edad",
            "Entidad",
            "Historia Clínica",
        ]
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        
        for persona in centro.lista_pacientes:
            
            escritor.writerow(
                {
                    "Centro": centro.nombre,
                    "Especialidad": persona.devolver_tipo(),
                    "Nombre": persona.nombre,
                    "Sexo": persona.sexo,
                    "Edad": persona.edad,
                    "Entidad": persona.entidad,
                    "Historia Clínica": persona.historia if persona.historia else "Ninguna"
                }
            )

        print(
            f"\nSe han exportado los datos correctamente al archivo llamado: {nombre_del_archivo}"
        )


def exportar_datos_especialistas(centro: Hospital):
    
    nombre_del_archivo = "Reporte_Especialistas.csv"
    with open(nombre_del_archivo, mode="w", encoding="utf-8", newline="") as archivo:
        columnas = [
            "Centro",
            "Especialidad",
            "Nombre"
        ]
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        
        for persona in centro.lista_medicos:
            
            escritor.writerow(
                {
                    "Centro": centro.nombre,
                    "Especialidad": persona.especialidad,
                    "Nombre": persona.nombre
                }
            )

        print(
            f"\nSe han exportado los datos correctamente al archivo llamado: {nombre_del_archivo}"
        )



