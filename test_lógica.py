from unittest.mock import patch

from clases import Buzo, Hospital
from lógica import pedir_historia_clinica, pedir_ci


def test_pedir_historia_clinica(centro_de_prueba: Hospital, capsys):
    marcos = Buzo(
        "jhbg",
        "Marcos",
        "M",
        "39",
        "90100519381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        65345)
    centro_de_prueba.añadir_paciente(marcos)
    with patch("lógica.input", side_effect = ["wertcdf", "12345q", "-1234", "88888888",  "65345", "12345"]):
        resultado = pedir_historia_clinica(centro_de_prueba)
        assert resultado == 12345
    captured = capsys.readouterr()
    assert "No válido" in captured.out
    assert "Ya existe un paciente registrado con esa HC" in captured.out


def test_pedir_ci(centro_de_prueba: Hospital, capsys):
    marcos = Buzo(
            "jhbg",
            "Marcos",
            "M",
            "39",
            90100519381,
            "calle 3ra e/ Juan y Mella. La Habana",
            "UM 3114",
            65345)
    centro_de_prueba.añadir_paciente(marcos)
    with patch ("lógica.input", side_effect=["ewvr23", "123", "9999999999999", "90100519381", "96110719381"]):
        resultado = pedir_ci(centro_de_prueba)
    assert resultado == 96110719381
    captured = capsys.readouterr()
    assert "No válido" in captured.out
    assert "Ya existe un paciente registrado con ese carné de identidad" in captured.out
