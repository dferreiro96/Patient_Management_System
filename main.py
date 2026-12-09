from clases import Hospital
from lógica import exportar_datos, modulo_especialistas, modulo_pacientes
from menus import menu_inicial
from persistencia import (
    guardar_datos,
)
from utilidades import escoger_opcion


def main():
    programa = True
    print("\nSistema de gestión de pacientes")
    centro = Hospital()
    try:
        while programa:
            menu_inicial()
            opcion = escoger_opcion("\nOpción: ", [1, 2, 3, 4, 5])
            match opcion:
                case 1:
                    modulo_pacientes(centro)
                    return True
                case 2:
                    modulo_especialistas(centro)
                    return True
                case 3:
                    exportar_datos(centro)
                    return True
                case 4:
                    centro.mostrar_resumen()
                    return True
                case 5:
                    return False

    except KeyboardInterrupt:
        print("\n\n[!] Programa interrumpido por el usuario (Ctrl+C).")
        print("Guardando datos...")
        guardar_datos(centro)
        print("Datos guardados")
        return False

    except Exception as e:  # capturar errores inesperados  # noqa: BLE001
        print(f"\n[!] Ocurrió un error inesperado: {e}")
        print("Guardando datos...")
        guardar_datos(centro)
        print("Datos guardados")
        return False

    print("\nHa salido satisfactoriamente del programa.\n")


if __name__ == "__main__":
    main()
