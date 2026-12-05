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
