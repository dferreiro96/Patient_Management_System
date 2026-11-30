
from clases import Hospital
from lógica import (
    case2,
    contratar_medico,
    gestionar_busqueda_de_pacientes,
    gestionar_ingresar_paciente,
    mostrar_relacion_de_pacientes,
    mostrar_resumen, gestionar_mostrar_pacientes
)
from menus import menu, menu_inicial
from persistencia import exportar_datos, guardar_datos
from utilidades import escoger_opcion


def main():
    programa = True
    print("\nSistema de gestión de pacientes")
    centro = Hospital()
    try:
        while programa:
            menu_inicial()
            opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7])
            match opcion:
                case 1:
                    gestionar_ingresar_paciente(centro)
                case 2:
                    gestionar_busqueda_de_pacientes(centro)
                    
                case 3:
                    gestionar_mostrar_pacientes(centro)
                    if centro.lista_pacientes:
                        centro.mostrar_pacientes_ordenados_por_nombre(
                        )
                    else:
                        print("No se han introducido datos")
                        while True:
                            menu()
                            opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6, 7])
                            if hospital_actual:
                                match opcion:
                                    case 1:
                                        contratar_medico(
                                            lista_de_hospitales, hospital_actual
                                        )
                                    case 2:
                                        case2(hospital_actual, lista_de_hospitales)
                                    case 3:
                                        case3_mostrar_relacion_de_medicos(hospital_actual)
                                    case 4:
                                        mostrar_relacion_de_pacientes(hospital_actual)
                                    case 5:
                                        mostrar_resumen(hospital_actual)
                                    case 6:
                                        break
                                    case 7:
                                        programa = False
                                        break
                   # else:
                        print("\nNo se ha añadido ningún centro médico. Añada uno primero.")
                case 3:
                    try:
                        if lista_de_hospitales:
                            exportar_datos(lista_de_hospitales)
                        else: 
                            print("\nNo se ha añadido ningún centro médico. Añada uno primero.")
                    except PermissionError:
                        print(
                            "\nNo es posible guardar porque otra aplicación tiene abierto el programa. Ciérrelo e intente de nuevo."
                        )
                case 4:
                    break

    except KeyboardInterrupt:
        print("\n\n[!] Programa interrumpido por el usuario (Ctrl+C).")
        print("Guardando datos...")
        guardar_datos(lista_de_hospitales)
        print("Datos guardados")

    except Exception as e:  # capturar errores inesperados  # noqa: BLE001
        print(f"\n[!] Ocurrió un error inesperado: {e}")
        print("Guardando datos...")
        guardar_datos(lista_de_hospitales)
        print("Datos guardados")

    print("\nHa salido satisfactoriamente del programa.\n")


if __name__ == "__main__":
    main()
