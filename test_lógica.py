from unittest.mock import MagicMock, patch

from clases import PC, Asp, Hospital, Medico
from lógica import (
    buscar_paciente_por_ci,
    buscar_paciente_por_historia_clinica,
    busqueda_de_especialistas_por_especialidad,
    busqueda_de_especialistas_por_nombre,
    busqueda_de_pacientes_por_nombre,
    datos_generales_del_paciente,
    editar_ci,
    editar_direccion,
    editar_historia,
    editar_nombre,
    editar_tropas,
    eliminar_especialista,
    eliminar_paciente,
    eliminar_todos_los_pacientes,
    escoger_sexo,
    escoger_tropas,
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
    ingresar_paciente,
    ingresar_paciente_opcion_1,
    ingresar_paciente_opcion_2,
    modulo_especialistas,
    modulo_pacientes,
    pedir_ci,
    pedir_ci_sin_validar,
    pedir_historia_clinica,
    seleccionar_grados_armada,
    seleccionar_grados_terrestres,
    exportar_datos_medicos,
    exportar_datos_de_pacientes,
)


def test_pedir_historia_clinica(centro_de_prueba: Hospital, capsys):
    with patch(
        "lógica.input",
        side_effect=["wertcdf", "12345q", "-1234", "88888888", "12345", "55555"],
    ):
        resultado = pedir_historia_clinica(centro_de_prueba)
        assert resultado == "55555"
    captured = capsys.readouterr()
    assert "No válido" in captured.out
    assert "Ya existe un paciente registrado con esa HC" in captured.out


def test_pedir_ci(centro_de_prueba: Hospital, capsys):
    with patch(
        "lógica.input",
        side_effect=["ewvr23", "123", "9999999999999", "96110719381", "90100519381"],
    ):
        resultado = pedir_ci(centro_de_prueba)
    assert resultado == "90100519381"
    captured = capsys.readouterr()
    assert "No válido" in captured.out
    assert "Ya existe un paciente registrado con ese carné de identidad" in captured.out


def test_pedir_ci_sin_validar(capsys):
    with patch(
        "lógica.input", side_effect=["resgvr", "1234", "9999999999999", "1234567"]
    ):
        resultado = pedir_ci_sin_validar()
        assert resultado == "1234567"
    captured = capsys.readouterr()
    assert "No válido" in captured.out


def test_gestionar_añadir_especialista_exitoso(capsys):
    centro_falso = MagicMock()
    centro_falso.validar_medico.return_value = "Ambrosio"
    with (
        patch("lógica.validar_especialidad_medica", return_value="Patólogo"),
        patch("lógica.guardar_datos") as mock_guardar,
    ):
        gestionar_añadir_especialista(centro_falso)
    centro_falso.añadir_medico.assert_called_once()
    medico_agregado = centro_falso.añadir_medico.call_args[0][0]
    assert isinstance(medico_agregado, Medico)
    assert medico_agregado.nombre == "Ambrosio"
    assert medico_agregado.especialidad == "Patólogo"

    mock_guardar.assert_called_once_with(centro_falso)
    captured = capsys.readouterr()
    assert "Se ha contratado a" in captured.out


def test_gestionar_añadir_especialista_duplicado(capsys):
    centro_falso = MagicMock()
    centro_falso.validar_medico.return_value = None
    gestionar_añadir_especialista(centro_falso)
    centro_falso.añadir_medico.assert_not_called()
    captured = capsys.readouterr()
    assert "Ya existe un médico registrado con ese nombre" in captured.out


def test_escoger_sexo_M():
    with patch("lógica.escoger_opcion", return_value=1):
        resultado = escoger_sexo()
    assert resultado == "M"


def test_escoger_sexo_F():
    with patch("lógica.escoger_opcion", return_value=2):
        resultado = escoger_sexo()
    assert resultado == "F"


def test_escoger_tropas():
    with (
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.seleccionar_grados_terrestres", return_value="Cap."),
    ):
        resultado = escoger_tropas()
    assert resultado == "Cap."

    with (
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.seleccionar_grados_armada", return_value="Marinero"),
    ):
        resultado = escoger_tropas()
    assert resultado == "Marinero"

    with patch("lógica.escoger_opcion", return_value=3):
        resultado = escoger_tropas()
    assert resultado == "Civil"


def test_datos_generales_del_paciente(centro_de_prueba):
    with (
        patch("lógica.escoger_sexo", return_value="M"),
        patch("lógica.escoger_tropas", return_value="Civil"),
        patch("lógica.pedir_edad", return_value=25),
        patch("lógica.pedir_ci", return_value="96110719382"),
        patch("lógica.pedir_texto", side_effect=["fervgtr", "fervgsergv"]),
    ):
        resultado = datos_generales_del_paciente("Alfonso", centro_de_prueba)
    assert resultado == ("M", "Civil", 25, "96110719382", "fervgtr", "fervgsergv")


def test_gestionar_ingresar_paciente(capsys):
    centro_falso = MagicMock()
    centro_falso.validar_paciente.side_effect = [None, "Pedro"]
    with patch("lógica.ingresar_paciente") as mock_ingresar:
        resultado = gestionar_ingresar_paciente(centro_falso)
    assert resultado == True
    mock_ingresar.assert_called_once_with("Pedro", centro_falso)
    captured = capsys.readouterr()
    assert "Ya registrado previamente" in captured.out


def test_ingresar_paciente_aspirante(centro_de_prueba):
    with (
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.ingresar_paciente_opcion_1") as mock_opcion1,
    ):
        assert ingresar_paciente("nombre", centro_de_prueba) == True
    mock_opcion1.assert_called_once_with("nombre", centro_de_prueba)


def test_ingresar_paciente_anual(centro_de_prueba):
    with (
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.ingresar_paciente_opcion_2") as mock_opcion2,
    ):
        assert ingresar_paciente("nombre", centro_de_prueba) == True
    mock_opcion2.assert_called_once_with("nombre", centro_de_prueba)


def test_ingresar_paciente_salir(centro_de_prueba):
    with patch("lógica.escoger_opcion", return_value=3):
        assert ingresar_paciente("nombre", centro_de_prueba) == False


def test_ingresar_paciente_opcion_2():
    centro_falso = MagicMock()
    datos_falsos = ("M", "Civil", 34, "95112345678", "ergcfewr", "erwgc")
    with (
        patch("lógica.datos_generales_del_paciente", return_value=datos_falsos),
        patch("lógica.pedir_historia_clinica", return_value="34567"),
        patch("lógica.menu_tipo_de_paciente"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.guardar_datos"),
    ):
        ingresar_paciente_opcion_2("Alejandro", centro_falso)
    centro_falso.añadir_paciente.assert_called_once()
    paciente_creado = centro_falso.añadir_paciente.call_args[0][0]
    assert isinstance(paciente_creado, PC)
    assert paciente_creado.nombre == "Alejandro"
    assert paciente_creado.historia == "34567"


def test_ingresar_paciente_opcion_1():
    centro_falso = MagicMock()
    datos_falsos = ("M", "Civil", 34, "95112345678", "ergcfewr", "erwgc")
    with (
        patch("lógica.datos_generales_del_paciente", return_value=datos_falsos),
        patch("lógica.guardar_datos"),
    ):
        ingresar_paciente_opcion_1("Nombre", centro_falso)
    centro_falso.añadir_paciente.assert_called_once()
    paciente_creado = centro_falso.añadir_paciente.call_args[0][0]
    assert isinstance(paciente_creado, Asp)
    assert paciente_creado.nombre == "Nombre"
    assert paciente_creado.edad == 34


def test_gestionar_busqueda_de_pacientes(centro_de_prueba):
    with (
        patch("lógica.menu_busqueda_de_pacientes"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.busqueda_de_pacientes_por_nombre"),
    ):
        assert gestionar_busqueda_de_pacientes(centro_de_prueba) == True
    with (
        patch("lógica.menu_busqueda_de_pacientes"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.buscar_paciente_por_historia_clinica"),
    ):
        assert gestionar_busqueda_de_pacientes(centro_de_prueba) == True
    with (
        patch("lógica.menu_busqueda_de_pacientes"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.buscar_paciente_por_ci"),
    ):
        assert gestionar_busqueda_de_pacientes(centro_de_prueba) == True
    with (
        patch("lógica.menu_busqueda_de_pacientes"),
        patch("lógica.escoger_opcion", return_value=4),
    ):
        assert gestionar_busqueda_de_pacientes(centro_de_prueba) == False


def test_gestionar_busqueda_de_pacientes_con_lista_de_pacientes_vacía(
    centro_de_prueba, capsys
):
    centro_de_prueba.lista_pacientes = []
    assert gestionar_busqueda_de_pacientes(centro_de_prueba) == False
    captured = capsys.readouterr()
    assert "No existe registro de pacientes" in captured.out


def test_gestionar_mostrar_pacientes(centro_de_prueba):
    with (
        patch("lógica.menu_mostrar_pacientes"),
        patch("lógica.escoger_opcion", return_value=1),
        patch.object(
            centro_de_prueba, "mostrar_pacientes_ordenados_por_nombre"
        ) as mock_mostrar,
    ):
        assert gestionar_mostrar_pacientes(centro_de_prueba) == True
    mock_mostrar.assert_called_once()


def test_gestionar_mostrar_pacientes_opcion_2(centro_de_prueba):
    with (
        patch("lógica.menu_mostrar_pacientes"),
        patch("lógica.escoger_opcion", return_value=2),
        patch.object(
            centro_de_prueba, "mostrar_pacientes_ordenados_por_especialidad"
        ) as mock_mostrar,
    ):
        assert gestionar_mostrar_pacientes(centro_de_prueba) == True
    mock_mostrar.assert_called_once()


def test_gestionar_mostrar_pacientes_opcion_3(centro_de_prueba):
    with (
        patch("lógica.menu_mostrar_pacientes"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert gestionar_mostrar_pacientes(centro_de_prueba) == False


def test_gestionar_mostrar_pacientes_sin_pacientes(centro_de_prueba, capsys):
    centro_de_prueba.lista_pacientes = []
    assert gestionar_mostrar_pacientes(centro_de_prueba) == False
    captured = capsys.readouterr()
    assert "Aún no se han añadido pacientes" in captured.out


def test_gestionar_mostrar_especialistas(centro_de_prueba):
    with (
        patch("lógica.menu_mostrar_especialistas"),
        patch("lógica.escoger_opcion", return_value=1),
        patch.object(
            centro_de_prueba, "mostrar_medicos_ordenados_por_nombre"
        ) as mock_mostrar,
    ):
        assert gestionar_mostrar_especialistas(centro_de_prueba)
    mock_mostrar.assert_called_once()


def test_gestionar_mostrar_especialistas_opcion_2(centro_de_prueba):
    with (
        patch("lógica.menu_mostrar_especialistas"),
        patch("lógica.escoger_opcion", return_value=2),
        patch.object(
            centro_de_prueba, "mostrar_medicos_ordenados_por_especialidad"
        ) as mock_mostrar,
    ):
        assert gestionar_mostrar_especialistas(centro_de_prueba)
    mock_mostrar.assert_called_once()


def test_gestionar_mostrar_especialistas_opcion_3(centro_de_prueba):
    with (
        patch("lógica.menu_mostrar_especialistas"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert gestionar_mostrar_especialistas(centro_de_prueba) == False


def test_gestionar_mostrar_especialistas_si_lista_medicos_esta_vacia(
    centro_de_prueba, capsys
):
    centro_de_prueba.lista_medicos = []
    assert gestionar_mostrar_especialistas(centro_de_prueba) == False
    captured = capsys.readouterr()
    assert "No se han registrado especialistas todavía" in captured.out


def test_gestionar_eliminar_pacientes_opcion_1(centro_de_prueba):
    # opción 1 (Eliminar paciente por nombre)
    with (
        patch("lógica.menu_eliminar"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.eliminar_paciente") as mock_eliminar,
    ):
        assert gestionar_eliminar_pacientes(centro_de_prueba)
    mock_eliminar.assert_called_once_with(centro_de_prueba)


def test_gestionar_eliminar_pacientes_opcion_2(centro_de_prueba):
    # opción 2 (Eliminar todos los pacientes)
    with (
        patch("lógica.menu_eliminar"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.eliminar_todos_los_pacientes") as mock_eliminar,
    ):
        assert gestionar_eliminar_pacientes(centro_de_prueba)
    mock_eliminar.assert_called_once_with(centro_de_prueba)


def test_gestionar_eliminar_pacientes_opcion_3(centro_de_prueba):
    # opción 3 (Salir)
    with (
        patch("lógica.menu_eliminar"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert gestionar_eliminar_pacientes(centro_de_prueba) == False


def test_eliminar_paciente_exitoso(centro_de_prueba):

    with (
        patch("lógica.pedir_nombre", return_value="Yaima"),
        patch("lógica.confirmacion_borrar", return_value=True),
    ):
        assert eliminar_paciente(centro_de_prueba)

    assert centro_de_prueba.buscar_paciente_por_nombre("Yaima") is None


def test_eliminar_paciente_no_exitoso(centro_de_prueba):

    with (
        patch("lógica.pedir_nombre", return_value="Yaima"),
        patch("lógica.confirmacion_borrar", return_value=False),
    ):
        assert eliminar_paciente(centro_de_prueba) == False

    assert centro_de_prueba.buscar_paciente_por_nombre("Yaima") is not None


def test_eliminar_paciente_no_existe(centro_de_prueba, capsys):

    with (
        patch("lógica.pedir_nombre", return_value="Homo Sapiens"),
    ):
        assert eliminar_paciente(centro_de_prueba) == False

    captured = capsys.readouterr()
    assert "Paciente no existe" in captured.out


def test_eliminar_especialista_exitoso(centro_de_prueba):

    with (
        patch("lógica.pedir_nombre", return_value="Yoel"),
        patch("lógica.confirmacion_borrar", return_value=True),
    ):
        assert eliminar_especialista(centro_de_prueba)

    assert centro_de_prueba.buscar_especialista_por_nombre("Yoel") is None


def test_eliminar_especialista_no_exitoso(centro_de_prueba):

    with (
        patch("lógica.pedir_nombre", return_value="Yoel"),
        patch("lógica.confirmacion_borrar", return_value=False),
    ):
        assert eliminar_especialista(centro_de_prueba) == False

    assert centro_de_prueba.buscar_especialista_por_nombre("Yoel") is not None


def test_eliminar_especialista_no_existe(centro_de_prueba, capsys):

    with (
        patch("lógica.pedir_nombre", return_value="Antonio"),
    ):
        assert eliminar_especialista(centro_de_prueba) == False
    captured = capsys.readouterr()
    assert "Especialista no existe" in captured.out


def test_eliminar_especialista_lista_medicos_vacia(centro_de_prueba, capsys):
    centro_de_prueba.lista_medicos = []
    assert eliminar_especialista(centro_de_prueba) == False
    captured = capsys.readouterr()
    assert "Aún no ha registrado ningún especialista" in captured.out


def test_gestionar_editar_especialistas(centro_de_prueba):
    # Simulamos editar el nombre de "Yoel" a "Yoel Jr"
    with (
        patch("lógica.pedir_nombre", side_effect=["Yoel", "Yoel Jr"]),
        patch("lógica.menu_editar_por_especialistas"),
        patch("lógica.escoger_opcion", return_value=1),
    ):
        assert gestionar_editar_especialistas(centro_de_prueba)

    assert centro_de_prueba.buscar_especialista_por_nombre("Yoel Jr") is not None


def test_gestionar_editar_especialistas_especialidad(centro_de_prueba):
    especialista = centro_de_prueba.buscar_especialista_por_nombre("Yoel")
    assert especialista.especialidad == "Clínico"
    # Cambiamos la especialidad de yoel de clinico a pediatra"
    with (
        patch("lógica.pedir_nombre", return_value="Yoel"),
        patch("lógica.menu_editar_por_especialistas"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.pedir_texto", return_value="Pediatra"),
    ):
        assert gestionar_editar_especialistas(centro_de_prueba)
        especialista = centro_de_prueba.buscar_especialista_por_nombre("Yoel")
        assert especialista.especialidad != "Clínico"
        assert especialista.especialidad == "Pediatra"


def test_gestionar_editar_especialistas_case_3(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Yoel"),
        patch("lógica.menu_editar_por_especialistas"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert gestionar_editar_especialistas(centro_de_prueba) == False


def test_gestionar_editar_especialistas_no_existe(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Mauro"),
    ):
        assert gestionar_editar_especialistas(centro_de_prueba) == False


def test_seleccionar_grados_terrestres():
    with (
        patch("lógica.menu_grados_terrestres"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert seleccionar_grados_terrestres() == "May."


def test_seleccionar_grados_armada():
    with (
        patch("lógica.menu_grados_armada"),
        patch("lógica.escoger_opcion", return_value=1),
    ):
        assert seleccionar_grados_armada() == "Cap Navío."


def test_editar_nombre(centro_de_prueba):
    assert centro_de_prueba.buscar_paciente_por_nombre("Mauricio") is None
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Yaima")
    with (
        patch("lógica.pedir_nombre", return_value="Mauricio"),
    ):
        assert editar_nombre(centro_de_prueba, paciente)
    assert centro_de_prueba.buscar_paciente_por_nombre("Yaima") is None
    assert centro_de_prueba.buscar_paciente_por_nombre("Mauricio") is not None


def test_editar_historia(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.historia == "123456"

    with (
        patch("lógica.pedir_historia_clinica", return_value="654321"),
    ):
        assert editar_historia(centro_de_prueba, paciente)
    assert paciente.historia != "123456"
    assert paciente.historia == "654321"


def test_editar_ci(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.carne_de_identidad == "96116519381"

    with (
        patch("lógica.pedir_ci", return_value="18391561169"),
    ):
        assert editar_ci(centro_de_prueba, paciente)
    assert paciente.carne_de_identidad != "96116519381"
    assert paciente.carne_de_identidad == "18391561169"


def test_editar_direccion(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.direccion == "calle 3ra e/ Martí y ernesto. La Habana"

    with (
        patch("lógica.pedir_texto", return_value="jhfjhxjeghk"),
    ):
        assert editar_direccion(centro_de_prueba, paciente)
    assert paciente.direccion != "calle 3ra e/ Martí y ernesto. La Habana"
    assert paciente.direccion == "jhfjhxjeghk"


def test_editar_tropas_opcion_1(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.grado_militar == "SO."
    with (
        patch("lógica.menu_seleccionar_tipo_de_tropas_modificado"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.seleccionar_grados_terrestres", return_value="May."),
    ):
        assert editar_tropas(centro_de_prueba, paciente)
    assert paciente.grado_militar != "SO."
    assert paciente.grado_militar == "May."


def test_editar_tropas_opcion_2(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    assert paciente.grado_militar == "SO."
    with (
        patch("lógica.menu_seleccionar_tipo_de_tropas_modificado"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.seleccionar_grados_armada", return_value="Marinero"),
    ):
        assert editar_tropas(centro_de_prueba, paciente)
    assert paciente.grado_militar != "SO."
    assert paciente.grado_militar == "Marinero"


def test_editar_tropas_opcion_3(centro_de_prueba):
    paciente = centro_de_prueba.buscar_paciente_por_nombre("Pedro")
    with (
        patch("lógica.menu_seleccionar_tipo_de_tropas_modificado"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert editar_tropas(centro_de_prueba, paciente) == False


def test_gestionar_editar_pacientes(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.editar_ci", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_opcion_1(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.editar_nombre", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_opcion_2(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.editar_historia", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_opcion_4(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=4),
        patch("lógica.editar_direccion", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_opcion_5(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=5),
        patch("lógica.editar_tropas", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_opcion_6(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=6),
        patch("lógica.cambiar_tipo_de_paciente", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_opcion_7(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Pedro"),
        patch("lógica.menu_editar_por"),
        patch("lógica.escoger_opcion", return_value=7),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba) == False


def test_gestionar_editar_pacientes_aspirante(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Oscar"),
        patch("lógica.menu_editar_por_asp"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.editar_tropas", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_aspirante_opcion_1(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Oscar"),
        patch("lógica.menu_editar_por_asp"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.editar_nombre", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_aspirante_opcion_2(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Oscar"),
        patch("lógica.menu_editar_por_asp"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.editar_ci", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_aspirante_opcion_4(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Oscar"),
        patch("lógica.menu_editar_por_asp"),
        patch("lógica.escoger_opcion", return_value=4),
        patch("lógica.editar_direccion", return_value=True),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba)


def test_gestionar_editar_pacientes_aspirante_opcion_5(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Oscar"),
        patch("lógica.menu_editar_por_asp"),
        patch("lógica.escoger_opcion", return_value=5),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba) == False


def test_gestionar_editar_pacientes_paciente_no_existe(centro_de_prueba, capsys):
    with (
        patch("lógica.pedir_nombre", return_value="Oscar Monteagudo"),
    ):
        assert gestionar_editar_pacientes(centro_de_prueba) == False

    captured = capsys.readouterr()
    assert "Paciente no existe" in captured.out


def test_buscar_paciente_por_historia_clinica(centro_de_prueba):
    with (
        patch("lógica.pedir_numero_historia_clinica", return_value="123456"),
    ):
        assert buscar_paciente_por_historia_clinica(centro_de_prueba)


def test_buscar_paciente_por_historia_clinica_no_existe(centro_de_prueba):
    with (
        patch("lógica.pedir_numero_historia_clinica", return_value="993456"),
    ):
        assert buscar_paciente_por_historia_clinica(centro_de_prueba) == False


def test_buscar_paciente_por_ci_paciente_no_existe(centro_de_prueba):
    with (
        patch("lógica.pedir_ci_sin_validar", return_value="12345678910"),
    ):
        assert buscar_paciente_por_ci(centro_de_prueba) == False


def test_buscar_paciente_por_ci(centro_de_prueba):
    with (
        patch("lógica.pedir_ci_sin_validar", return_value="60022019381"),
    ):
        assert buscar_paciente_por_ci(centro_de_prueba)


def test_busqueda_de_pacientes_por_nombre_no_existe(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Daniel"),
    ):
        assert busqueda_de_pacientes_por_nombre(centro_de_prueba) == False


def test_busqueda_de_pacientes_por_nombre(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Ana"),
    ):
        assert busqueda_de_pacientes_por_nombre(centro_de_prueba)


def test_busqueda_de_especialistas_por_nombre(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Yoel"),
    ):
        assert busqueda_de_especialistas_por_nombre(centro_de_prueba)


def test_busqueda_de_especialistas_por_nombre_no_existe(centro_de_prueba):
    with (
        patch("lógica.pedir_nombre", return_value="Mauro"),
    ):
        assert busqueda_de_especialistas_por_nombre(centro_de_prueba) == False


def test_busqueda_de_especialistas_por_especialidad(centro_de_prueba):
    with (
        patch("lógica.pedir_texto", return_value="Clínico"),
    ):
        assert busqueda_de_especialistas_por_especialidad(centro_de_prueba)


def test_busqueda_de_especialistas_por_especialidad_no_existe(centro_de_prueba):
    with (
        patch("lógica.pedir_texto", return_value="dermatólogo"),
    ):
        assert busqueda_de_especialistas_por_especialidad(centro_de_prueba) == False


def test_eliminar_pacientes_sin_paciente(centro_de_prueba):
    centro_de_prueba.lista_pacientes = []
    assert eliminar_paciente(centro_de_prueba) == False


def test_eliminar_todos_los_pacientes_sin_pacientes(centro_de_prueba):
    centro_de_prueba.lista_pacientes = []
    assert eliminar_todos_los_pacientes(centro_de_prueba) == False


def test_eliminar_todos_los_pacientes(centro_de_prueba):
    with (
        patch("lógica.confirmacion_borrar", return_value=True),
    ):
        assert eliminar_todos_los_pacientes(centro_de_prueba)


def test_eliminar_todos_los_pacientes_false(centro_de_prueba):
    with (
        patch("lógica.confirmacion_borrar", return_value=False),
    ):
        assert eliminar_todos_los_pacientes(centro_de_prueba) == False


def test_gestionar_eliminar_especialista(centro_de_prueba):
    with (
        patch("lógica.eliminar_especialista", return_value=True),
    ):
        assert gestionar_eliminar_especialista(centro_de_prueba)


def test_gestionar_eliminar_especialista_false(centro_de_prueba):
    with (
        patch("lógica.eliminar_especialista", return_value=False),
    ):
        assert gestionar_eliminar_especialista(centro_de_prueba)


def test_gestionar_busqueda_de_especialistas_no_existe(centro_de_prueba):
    centro_de_prueba.lista_medicos = []
    assert gestionar_busqueda_de_especialistas(centro_de_prueba) == False


def test_gestionar_busqueda_de_especialistas(centro_de_prueba):
    with (
        patch("lógica.menu_busqueda_de_especialistas"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.busqueda_de_especialistas_por_nombre", return_value=True),
    ):
        assert gestionar_busqueda_de_especialistas(centro_de_prueba)


def test_gestionar_busqueda_de_especialistas_opcion_2(centro_de_prueba):
    with (
        patch("lógica.menu_busqueda_de_especialistas"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.busqueda_de_especialistas_por_especialidad", return_value=True),
    ):
        assert gestionar_busqueda_de_especialistas(centro_de_prueba)


def test_gestionar_busqueda_de_especialistas_opcion_3(centro_de_prueba):
    with (
        patch("lógica.menu_busqueda_de_especialistas"),
        patch("lógica.escoger_opcion", return_value=3),
    ):
        assert gestionar_busqueda_de_especialistas(centro_de_prueba) == False


def test_modulo_pacientes(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.gestionar_ingresar_paciente", return_value=True),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.gestionar_ingresar_paciente", return_value=False),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_2(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.gestionar_busqueda_de_pacientes", return_value=True),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_2_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.gestionar_busqueda_de_pacientes", return_value=False),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_3(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.gestionar_busqueda_de_pacientes", return_value=True),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_3_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.gestionar_busqueda_de_pacientes", return_value=False),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_4(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=4),
        patch("lógica.gestionar_editar_pacientes", return_value=True),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_4_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=4),
        patch("lógica.gestionar_editar_pacientes", return_value=False),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_5(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=5),
        patch("lógica.gestionar_eliminar_pacientes", return_value=True),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_5_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=5),
        patch("lógica.gestionar_eliminar_pacientes", return_value=False),
    ):
        assert modulo_pacientes(centro_de_prueba) == True


def test_modulo_pacientes_opcion_6(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_pacientes"),
        patch("lógica.escoger_opcion", return_value=6),
    ):
        assert modulo_pacientes(centro_de_prueba) == False


def test_modulo_especialistas(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.gestionar_añadir_especialista", return_value=True),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=1),
        patch("lógica.gestionar_añadir_especialista", return_value=False),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_2(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.gestionar_busqueda_de_especialistas", return_value=True),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_2_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=2),
        patch("lógica.gestionar_busqueda_de_especialistas", return_value=False),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_3(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.gestionar_mostrar_especialistas", return_value=True),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_3_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=3),
        patch("lógica.gestionar_mostrar_especialistas", return_value=False),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_4(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=4),
        patch("lógica.gestionar_editar_especialistas", return_value=True),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_4_false(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=4),
        patch("lógica.gestionar_editar_especialistas", return_value=False),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_5(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=5),
        patch("lógica.gestionar_eliminar_especialista", return_value=True),
    ):
        assert modulo_especialistas(centro_de_prueba) == True


def test_modulo_especialistas_opcion_6(centro_de_prueba):
    with (
        patch("lógica.menu_inicial_especialistas"),
        patch("lógica.escoger_opcion", return_value=6),
    ):
        assert modulo_especialistas(centro_de_prueba) == False


def test_exportar_datos_medicos_válido(centro_de_prueba):
    assert exportar_datos_medicos(centro_de_prueba) == True


def test_exportar_datos_medicos_lista_vacia(centro_de_prueba):
    centro_de_prueba.lista_medicos = []
    assert exportar_datos_medicos(centro_de_prueba) == False


def test_exportar_datos_medicos_archivo_abierto(centro_de_prueba):
    with (
        patch("lógica.exportar_datos_especialistas", side_effect=PermissionError),
    ):
        assert exportar_datos_medicos(centro_de_prueba) == False


def test_exportar_datos_pacientes_válido(centro_de_prueba):
    assert exportar_datos_de_pacientes(centro_de_prueba) == True


def test_exportar_datos_pacientes_lista_vacia(centro_de_prueba):
    centro_de_prueba.lista_pacientes = []
    assert exportar_datos_de_pacientes(centro_de_prueba) == False


def test_exportar_datos_pacientes_archivo_abierto(centro_de_prueba):
    with (
        patch("lógica.exportar_datos_pacientes", side_effect=PermissionError),
    ):
        assert exportar_datos_de_pacientes(centro_de_prueba) == False
