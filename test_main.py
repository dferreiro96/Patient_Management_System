from unittest.mock import patch

from main import main


def test_main():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", return_value=1),
        patch("main.modulo_pacientes", return_value=True),
    ):
        assert main()


def test_main_opcion_1_false():
    with (
        patch("main.menu_inicial"),
        patch("main.escoger_opcion", return_value=1),
        patch("main.modulo_pacientes", return_value=False),
    ):
        assert main()
