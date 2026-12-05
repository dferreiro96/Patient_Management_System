from unittest.mock import patch

from clases import Buzo
from lógica import pedir_historia_clinica


def test_pedir_historia_clinica(centro_de_prueba, capsys):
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
