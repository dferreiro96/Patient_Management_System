from clases import Hospital
from lógica import (
    modulo_especialistas,
    modulo_pacientes,
)
from menus import menu_modulos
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
                modulo_pacientes(centro)
            elif opcion == 2:
                modulo_especialistas(centro)
            elif opcion == 3:
                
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
