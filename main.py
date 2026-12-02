from clases import Hospital
from lógica import (
    gestionar_añadir_especialista,
    gestionar_busqueda_de_especialistas,
    gestionar_busqueda_de_pacientes,
    gestionar_editar_especialistas,
    gestionar_editar_pacientes,
    gestionar_eliminar_especialista,
    gestionar_eliminar_pacientes,
    gestionar_ingresar_paciente,
    gestionar_mostrar_especialistas,
    gestionar_mostrar_pacientes,
)
from menus import menu_inicial_especialistas, menu_inicial_pacientes, menu_modulos
from persistencia import (
    exportar_datos_especialistas,
    exportar_datos_pacientes,
    guardar_datos,
)
from utilidades import escoger_opcion


def main():
    programa = True
    print("\nSistema de gestión de pacientes")
    centro = Hospital()
    try:
        while programa:
            menu_modulos()
            opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5])
            if opcion == 1:
                menu_inicial_pacientes()
                opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
                match opcion:
                    case 1:
                        gestionar_ingresar_paciente(centro)
                    case 2:
                        gestionar_busqueda_de_pacientes(centro)
                    case 3:
                        gestionar_mostrar_pacientes(centro)
                    case 4:
                        gestionar_editar_pacientes(centro)
                    case 5:
                        gestionar_eliminar_pacientes(centro)
                    case 6:
                        break

            elif opcion == 2:
                menu_inicial_especialistas()
                opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5, 6])
                match opcion:
                    case 1:
                        gestionar_añadir_especialista(centro)
                    case 2:
                        gestionar_busqueda_de_especialistas(centro)
                    case 3:
                        gestionar_mostrar_especialistas(centro)
                    case 4:
                        gestionar_editar_especialistas(centro)
                    case 5:
                        gestionar_eliminar_especialista(centro)
                    case 6:
                        break
            elif opcion == 3:
                try:
                    if centro.lista_pacientes:
                        exportar_datos_pacientes(centro)
                        print("\nSe han exportado los datos de los pacientes.")
                    else:
                        print("\nNo se ha añadido ningún paciente. Añada uno primero.")
                    if centro.lista_medicos:
                        exportar_datos_especialistas(centro)
                        print("\nSe han exportado los datos de los especialistas.")
                    else:
                        print(
                            "\nNo se ha añadido ningún especialista. Añada uno primero."
                        )
                except PermissionError:
                    print(
                        "\nNo es posible guardar porque otra aplicación tiene abierto el programa. Ciérrelo e intente de nuevo."
                    )
            elif opcion == 4:
                centro.mostrar_resumen()
            else:
                break

    except KeyboardInterrupt:
        print("\n\n[!] Programa interrumpido por el usuario (Ctrl+C).")
        print("Guardando datos...")
        guardar_datos(centro)
        print("Datos guardados")

    except Exception as e:  # capturar errores inesperados  # noqa: BLE001
        print(f"\n[!] Ocurrió un error inesperado: {e}")
        print("Guardando datos...")
        guardar_datos(centro)
        print("Datos guardados")

    print("\nHa salido satisfactoriamente del programa.\n")


if __name__ == "__main__":
    main()
