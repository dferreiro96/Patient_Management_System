from unittest.mock import patch

from clases import Buzo, Hospital
from lógica import pedir_ci, pedir_historia_clinica, pedir_ci_sin_validar


def test_pedir_historia_clinica(centro_de_prueba: Hospital, capsys):
    with patch("lógica.input", side_effect = ["wertcdf", "12345q", "-1234", "88888888",  "12345", "55555"]):
        resultado = pedir_historia_clinica(centro_de_prueba)
        assert resultado == "55555"
    captured = capsys.readouterr()
    assert "No válido" in captured.out
    assert "Ya existe un paciente registrado con esa HC" in captured.out


def test_pedir_ci(centro_de_prueba: Hospital, capsys):
    with patch ("lógica.input", side_effect=["ewvr23", "123", "9999999999999", "96110719381", "90100519381"]):
        resultado = pedir_ci(centro_de_prueba)
    assert resultado == "90100519381"
    captured = capsys.readouterr()
    assert "No válido" in captured.out
    assert "Ya existe un paciente registrado con ese carné de identidad" in captured.out
    
    
def test_pedir_ci_sin_validar(capsys):
    with patch ("lógica.input", side_effect = ["resgvr", "1234", "9999999999999", "1234567"]):
        resultado = pedir_ci_sin_validar()
        assert resultado == "1234567"
    captured = capsys.readouterr()
    assert "No válido" in captured.out
