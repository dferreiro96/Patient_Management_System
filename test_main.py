from unittest.mock import patch

from main import main


def test_main():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", side_effect=[1, 5]),
        patch("main.modulo_pacientes", return_value=True),
    ):
        assert main()


def test_main_opcion_1_false():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", side_effect=[1, 5]),
        patch("main.modulo_pacientes", return_value=False),
    ):
        assert main()


def test_main_opcion_2():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", side_effect=[2, 5]),
        patch("main.modulo_especialistas", return_value=True),
    ):
        assert main()


def test_main_opcion_2_false():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", side_effect=[2, 5]),
        patch("main.modulo_especialistas", return_value=False),
    ):
        assert main()


def test_main_opcion_3():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", side_effect=[3, 5]),
        patch("main.exportar_datos", return_value=True),
    ):
        assert main()


def test_main_opcion_4(centro_de_prueba):
    with (
        patch("main.Hospital", return_value=centro_de_prueba),
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", side_effect=[4, 5]),
        patch.object(centro_de_prueba, "mostrar_resumen") as mock_mostrar,
    ):
        assert main()
    mock_mostrar.assert_called_once()


def test_main_opcion_5(capsys):
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", return_value=5),
    ):
        assert main() == True
    captured = capsys.readouterr()
    assert "Ha salido satisfactoriamente del programa" in captured.out


def test_main_keyboardinterrupt():
    with (
        patch("main.menu_inicial", side_effect=KeyboardInterrupt),
        patch("main.guardar_datos") as mock_guardar,
    ):
        assert main() == False
    mock_guardar.assert_called_once()


def test_main_exception():
    with (
        patch("main.menu_inicial", side_effect=Exception),
        patch("main.guardar_datos") as mock_guardar,
    ):
        assert main() == False
    mock_guardar.assert_called_once()
