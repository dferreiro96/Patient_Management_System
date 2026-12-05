import json
import os
from unittest.mock import patch

import pytest

from clases import (
    NC,
    P_DRON,
    PB,
    PC,
    PGM,
    PH,
    PT,
    TMA,
    Asp,
    Buzo,
    Hospital,
    Medico,
    Nav,
)
from persistencia import guardar_datos


@pytest.fixture
def centro_de_prueba(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    mi_centro = Hospital()
    ana = NC(
        "May.",
        "Ana",
        "F",
        "34",
        "96110719381",
        "calle 3ra e/ Martí y Mella. La Habana",
        "UM 2100",
        "12345",
    )
    pedro = P_DRON(
        "SO.",
        "Pedro",
        "M",
        "65",
        "96116519381",
        "calle 3ra e/ Martí y ernesto. La Habana",
        "UM 2100",
        "123456",
    )
    juan = PC(
        "Cor.",
        "Juan",
        "M",
        "62",
        "64110719381",
        "calle 2da e/ Martí y Mella. La Habana",
        "UM 9598",
        "65345",
    )
    yaima = PH(
        "Cap.",
        "Yaima",
        "F",
        "45",
        "79123119381",
        "calle A e/ Juan y Mella. La Habana",
        "UM 1398",
        "83345",
    )
    sisi = PT(
        "May.",
        "Sisi",
        "M",
        "46",
        "80101619381",
        "calle JUlio e/ Juan y Mella. La Habana",
        "UM 1398",
        "82347",
    )
    marta = Buzo(
        "Civil",
        "Marta",
        "F",
        "65",
        "60071419381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "CIM-UH",
        "21345",
    )
    maira = Buzo(
        "Comb",
        "Maira",
        "F",
        "64",
        "59070619381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "S/R",
        "30345",
    )
    pompa = PB(
        "SO",
        "Pompa",
        "M",
        "51",
        "70022619381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 1398",
        "33345",
    )
    ariam = PGM(
        "Tte Cor.",
        "Ariam",
        "M",
        "44",
        "78081519381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 1024",
        "82745",
    )
    dayana = TMA(
        "Civil",
        "Dayana",
        "F",
        "36",
        "89052519381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "Sermar",
        "22345",
    )
    mayelin = Nav(
        "Tte",
        "Mayelín",
        "F",
        "50",
        "79010419381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "S/R",
        "52345",
    )
    oscar = Asp(
        "Tte Frag.",
        "Oscar",
        "M",
        "62",
        "60022019381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
    )
    david = Buzo(
        "Sold.",
        "David",
        "M",
        "33",
        "92102419381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        "45345",
    )
    yoel = Medico("Yoel", "Clínico")
    marcos = Buzo(
        "1er Tte.",
        "Daniel",
        "M",
        "30",
        "96r00719381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        "82345",
    )
    sexo = Buzo(
        "1er Tte.",
        "Sexo",
        "K",
        "30",
        "96760719381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        "12345",
    )
    marcos = Buzo(
        "jhbg",
        "Marcos",
        "M",
        "39",
        "90100519381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        "65345",
    )
    ramon = Buzo(
        "1er Tte.",
        "Ramón",
        "M",
        "3h0",
        "96200719381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        "82345",
    )
    carlos = Buzo(
        "1er Tte.",
        "Carlos",
        "M",
        "380",
        "96100719381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 3114",
        "82385",
    )
    historiarepetiad = PGM(
        "Tte Cor.",
        "historiarepetiad",
        "M",
        "44",
        "78081719381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 1024",
        "82745",
    )
    Carnerepetido = Buzo(
        "Civil",
        "Carnerepetido",
        "F",
        "65",
        "60071419381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "CIM-UH",
        "29345",
    )
    francisco = Medico("francisco", "Ortopédico")
    mi_centro.lista_pacientes.extend(
        [
            ana,
            pedro,
            juan,
            yaima,
            sisi,
            marta,
            maira,
            pompa,
            ariam,
            dayana,
            mayelin,
            oscar,
            david,
        ]
    )
    mi_centro.lista_medicos.extend([yoel, francisco])
    return mi_centro


@pytest.fixture
def paciente_de_prueba(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    magalys = NC(
        "May.",
        "Magalys",
        "F",
        "74",
        "66110719381",
        "calle 3ra e/ Martí y Mella. La Habana",
        "UM 2100",
        "92345",
    )
    return magalys


def test_comprobar_nombre_paciente(centro_de_prueba: Hospital):
    assert centro_de_prueba.comprobar_nombre_paciente("Yaima") == True
    assert centro_de_prueba.comprobar_nombre_paciente("Yaima Matos") == False


def test_comprobar_ci(centro_de_prueba: Hospital):
    assert centro_de_prueba.comprobar_carne_de_identidad("89052519381") == True
    assert centro_de_prueba.comprobar_carne_de_identidad("123456789011") == False


def test_comprobar_nombre_medicos(centro_de_prueba: Hospital):
    assert centro_de_prueba.comprobar_nombre_medicos("Yoel") == True
    assert centro_de_prueba.comprobar_nombre_medicos("Daniel") == False


def test_añadir_medico(centro_de_prueba: Hospital):
    cantidad = len(centro_de_prueba.lista_medicos)
    assert centro_de_prueba.comprobar_nombre_medicos("Raúl") == False
    medico = Medico("Raúl", "Gastro")
    centro_de_prueba.añadir_medico(medico)
    assert centro_de_prueba.comprobar_nombre_medicos("Raúl") == True
    assert len(centro_de_prueba.lista_medicos) == cantidad + 1
    assert medico in centro_de_prueba.lista_medicos


def test_añadir_paciente(centro_de_prueba: Hospital):
    assert centro_de_prueba.comprobar_nombre_paciente("Raúl") == False
    raul = PGM(
        "Tte Cor.",
        "Raúl",
        "M",
        "44",
        "78081519381",
        "calle 3ra e/ Juan y Mella. La Habana",
        "UM 1024",
        "82745",
    )
    centro_de_prueba.añadir_paciente(raul)
    assert centro_de_prueba.comprobar_nombre_paciente("Raúl") == True
    assert raul in centro_de_prueba.lista_pacientes


def test_validar_medico(centro_de_prueba: Hospital):
    nombre = "Patricia"
    nombre2 = "Yoel"

    with patch("clases.validar_nombre", return_value=nombre):
        assert centro_de_prueba.validar_medico() is not None
    with patch("clases.validar_nombre", return_value=nombre2):
        assert centro_de_prueba.validar_medico() is None


def test_validar_paciente(centro_de_prueba: Hospital):
    nombre = "Yaima"
    nombre2 = "Abascal"
    with patch("clases.validar_nombre", return_value=nombre):
        assert centro_de_prueba.validar_paciente() is None
    with patch("clases.validar_nombre", return_value=nombre2):
        assert centro_de_prueba.validar_paciente() is not None


def test_buscar_paciente_por_nombre(centro_de_prueba: Hospital):
    assert centro_de_prueba.buscar_paciente_por_nombre("Yaima") is not None
    assert centro_de_prueba.buscar_paciente_por_nombre("Perencejo") is None


def test_buscar_especialista_por_nombre(centro_de_prueba: Hospital):
    assert centro_de_prueba.buscar_especialista_por_nombre("Yoel") is not None
    assert centro_de_prueba.buscar_especialista_por_nombre("Perencejo") is None


def test_buscar_especialista_por_especialidad(centro_de_prueba: Hospital):
    assert centro_de_prueba.buscar_especialista_por_especialidad("MGI") == []
    assert centro_de_prueba.buscar_especialista_por_especialidad("Clínico") != []


def test_buscar_paciente_por_historia_clinica(centro_de_prueba: Hospital):
    assert centro_de_prueba.buscar_paciente_por_historia_clinica("22345") is not None
    assert centro_de_prueba.buscar_paciente_por_historia_clinica("8234543234") is None


def test_mostrar_medicos_ordenados_por_especialidad(centro_de_prueba: Hospital, capsys):
    assert centro_de_prueba.mostrar_medicos_ordenados_por_especialidad() is None
    centro_de_prueba.mostrar_medicos_ordenados_por_especialidad()
    capturado = capsys.readouterr()
    assert "Total de especialistas:" in capturado.out
    assert "Yoel" in capturado.out


def test_mostrar_medicos_ordenados_por_nombre(centro_de_prueba: Hospital, capsys):
    assert centro_de_prueba.mostrar_medicos_ordenados_por_nombre() is None
    centro_de_prueba.mostrar_medicos_ordenados_por_nombre()
    capturado = capsys.readouterr()
    assert "Total de especialistas:" in capturado.out
    assert "Yoel" in capturado.out


def test_mostrar_pacientes_ordenados_por_especialidad(
    centro_de_prueba: Hospital, capsys
):
    assert centro_de_prueba.mostrar_pacientes_ordenados_por_especialidad() is None
    centro_de_prueba.mostrar_pacientes_ordenados_por_especialidad()
    capturado = capsys.readouterr()
    assert "Total de pacientes en la base de datos:" in capturado.out
    assert "Yoel" not in capturado.out
    assert "David" in capturado.out


def test_mostrar_pacientes_ordenados_por_nombre(centro_de_prueba: Hospital, capsys):
    assert centro_de_prueba.mostrar_pacientes_ordenados_por_nombre() is None
    centro_de_prueba.mostrar_pacientes_ordenados_por_nombre()
    capturado = capsys.readouterr()
    assert "Total de pacientes en la base de datos:" in capturado.out
    assert "Yoel" not in capturado.out
    assert "David" in capturado.out


def test_guardar_descargar_datos(centro_de_prueba: Hospital):
    guardar_datos(centro_de_prueba)
    assert os.path.exists("Datos_hospital.json") == True
    assert centro_de_prueba.descargar_datos() is not None
    assert guardar_datos(centro_de_prueba) is None
    with patch("clases.open", side_effect=FileNotFoundError):
        assert centro_de_prueba.descargar_datos() == ([], [])
    otra = Hospital()
    assert [c.nombre for c in otra.lista_pacientes] == [
        "Ana",
        "Pedro",
        "Juan",
        "Yaima",
        "Sisi",
        "Marta",
        "Maira",
        "Pompa",
        "Ariam",
        "Dayana",
        "Mayelín",
        "Oscar",
        "David",
    ]
    assert isinstance(otra.lista_pacientes[0], NC)
    assert isinstance(otra.lista_pacientes[1], P_DRON)
    assert isinstance(otra.lista_pacientes[2], PC)
    assert isinstance(otra.lista_pacientes[12], Buzo)


def test_descargar_datos_corruptos(centro_de_prueba: Hospital, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    datos_malos = ["Esto no es un json válido"]
    with open("Datos_hospital.json", "w", encoding="utf-8-sig") as archivo:
        json.dump(datos_malos, archivo, ensure_ascii=False, indent=4)  # Valueerror
    assert centro_de_prueba.descargar_datos() == ([], [])
    assert os.path.exists("Datos.back") == True

    datos_malos = [{"nombre": "Dunia"}, {"Tipo": "Medico"}]  # keyerror
    with open("Datos_hospital.json", "w", encoding="utf-8-sig") as archivo:
        json.dump(datos_malos, archivo, ensure_ascii=False, indent=4)
    assert centro_de_prueba.descargar_datos() == ([], [])
    assert os.path.exists("Datos.back") == True

    datos_malos = {"nombre": "Dunia", "Tipo": "Medico"}  # typeerror
    with open("Datos_hospital.json", "w", encoding="utf-8-sig") as archivo:
        json.dump(datos_malos, archivo, ensure_ascii=False, indent=4)
    assert centro_de_prueba.descargar_datos() == ([], [])
    assert os.path.exists("Datos.back") == True


def test_modificar_nombre(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert (
        centro_de_prueba.modificar_nombre(centro_de_prueba, paciente, "Juan") == False
    )
    assert (
        centro_de_prueba.modificar_nombre(centro_de_prueba, paciente, "Patricio")
        == True
    )
    assert centro_de_prueba.buscar_paciente_por_nombre("Patricio") is not None
    assert centro_de_prueba.buscar_paciente_por_nombre("Pedro") is None


def test_modificar_entidad(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.entidad == "UM 2100"
    assert (
        centro_de_prueba.modificar_entidad(centro_de_prueba, paciente, "4349") == True
    )
    assert paciente.entidad == "4349"


def test_modificar_especialidad_medica(centro_de_prueba: Hospital):
    assert centro_de_prueba.buscar_especialista_por_especialidad("Gastro") == []
    medico = centro_de_prueba.buscar_especialista_por_nombre("Yoel")
    assert (
        centro_de_prueba.modificar_especialidad_medica(
            centro_de_prueba, medico, "Gastro"
        )
        == True
    )
    assert centro_de_prueba.buscar_especialista_por_especialidad("Gastro") != []
    assert centro_de_prueba.buscar_especialista_por_especialidad("Clínico") == []


def test_modificar_historia(centro_de_prueba: Hospital):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert centro_de_prueba.buscar_paciente_por_historia_clinica("123456") is not None
    assert (
        centro_de_prueba.modificar_historia(centro_de_prueba, paciente, "99999") == True
    )
    assert centro_de_prueba.buscar_paciente_por_historia_clinica("99999") is not None
    assert centro_de_prueba.buscar_paciente_por_historia_clinica("123456") is None


def test_modificar_ci(centro_de_prueba: Hospital):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert centro_de_prueba.buscar_paciente_por_ci("96116519381") is not None
    assert centro_de_prueba.buscar_paciente_por_ci("66778844532") is None
    assert (
        centro_de_prueba.modificar_ci(centro_de_prueba, paciente, "66778844532") == True
    )
    assert centro_de_prueba.buscar_paciente_por_ci("66778844532") is not None
    assert centro_de_prueba.buscar_paciente_por_ci("96116519381") is None


def test_modificar_grado(centro_de_prueba: Hospital):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.grado_militar == "SO."  # type: ignore
    assert centro_de_prueba.modificar_grado(centro_de_prueba, paciente, "Cap.") == True
    assert paciente.grado_militar == "Cap."  # type: ignore


def test_modificar_direccion(centro_de_prueba: Hospital):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.direccion == "calle 3ra e/ Martí y ernesto. La Habana"
    assert (
        centro_de_prueba.modificar_direccion(centro_de_prueba, paciente, "rfvghregv")
        == True
    )
    assert paciente.direccion == "rfvghregv"


def test_eliminar_pacientes(centro_de_prueba: Hospital):
    assert centro_de_prueba.eliminar_pacientes(False, centro_de_prueba) == False
    assert centro_de_prueba.buscar_paciente_por_nombre("Pedro") is not None
    assert centro_de_prueba.eliminar_pacientes(True, centro_de_prueba) == True
    assert centro_de_prueba.buscar_paciente_por_nombre("Pedro") is None


def test_eliminar_paciente_por_nombre(centro_de_prueba: Hospital):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert (
        centro_de_prueba.eliminar_paciente_por_nombre(paciente, False, centro_de_prueba)
        == False
    )
    assert centro_de_prueba.buscar_paciente_por_nombre("Pedro") is not None
    assert (
        centro_de_prueba.eliminar_paciente_por_nombre(paciente, True, centro_de_prueba)
        == True
    )
    assert centro_de_prueba.buscar_paciente_por_nombre("Pedro") is None


def test_eliminar_especialista_por_nombre(centro_de_prueba: Hospital):
    medico = centro_de_prueba.buscar_especialista_por_nombre("Yoel")
    assert (
        centro_de_prueba.eliminar_especialista_por_nombre(
            medico, False, centro_de_prueba
        )
        == False
    )
    assert centro_de_prueba.buscar_especialista_por_nombre("Yoel") is not None
    assert (
        centro_de_prueba.eliminar_especialista_por_nombre(
            medico, True, centro_de_prueba
        )
        == True
    )
    assert centro_de_prueba.buscar_especialista_por_nombre("Yoel") is None


def test_mostrar_resumen(centro_de_prueba: Hospital, capsys):
    centro_de_prueba.mostrar_resumen()
    captured = capsys.readouterr()
    assert "RESUMEN" in captured.out
    assert "Lista de médicos contratados" in captured.out
    assert "Lista de pacientes" in captured.out
    assert centro_de_prueba.nombre in captured.out


def test_str_paciente(centro_de_prueba: Hospital):
    ana = centro_de_prueba.buscar_paciente_por_nombre("Ana")
    texto = str(ana)
    assert "Ana" in texto
    assert "34 años de edad" in texto


def test_mostrar_info(paciente_de_prueba):
    texto = paciente_de_prueba.mostrar_info()
    assert "Magalys" in texto
