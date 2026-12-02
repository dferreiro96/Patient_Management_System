import json
import shutil

from persistencia import guardar_datos
from utilidades import validar_nombre


class Paciente:
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia=None,
    ):
        self.grado_militar = grado_militar
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.entidad = entidad
        self.historia = historia
        self.carne_de_identidad = carne_de_identidad
        self.direccion = direccion

    def devolver_tipo(self):
        tipo = self.__class__.__name__
        return tipo

    def mostrar_info(self):
        return self.nombre

    def __str__(self):
        tipo = self.devolver_tipo()
        historia_a_mostrar = self.historia if self.historia != None else "Aspirante"
        return f"Paciente: {tipo} {self.grado_militar} {self.nombre}, Sexo {self.sexo}, {self.edad} años de edad. Entidad: {self.entidad}. Historia clínica: {historia_a_mostrar}"


class Buzo(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class PC(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class PH(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class PT(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class NC(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class PB(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class PGM(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class P_DRON(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class TMA(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class Nav(Paciente):
    def __init__(
        self,
        grado_militar,
        nombre,
        sexo,
        edad,
        carne_de_identidad,
        direccion,
        entidad,
        historia,
    ):
        super().__init__(
            grado_militar,
            nombre,
            sexo,
            edad,
            carne_de_identidad,
            direccion,
            entidad,
            historia,
        )
        self.historia = historia


class Asp(Paciente):
    def __init__(
        self, grado_militar, nombre, sexo, edad, carne_de_identidad, direccion, entidad
    ):
        super().__init__(
            grado_militar, nombre, sexo, edad, carne_de_identidad, direccion, entidad
        )


class Medico:
    def __init__(self, nombre, especialidad):

        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"Dr(a): {self.nombre}, {self.especialidad}"

    def devolver_tipo(self):
        return self.__class__.__name__


class Hospital:
    def __init__(self):

        self.nombre = "CEMAS"
        self.lista_pacientes, self.lista_medicos = self.descargar_datos()

    def comprobar_nombre_paciente(self, nombre):
        return bool(any(nombre == paciente.nombre for paciente in self.lista_pacientes))

    def comprobar_carne_de_identidad(self, ci):
        return bool(
            any(ci == paciente.carne_de_identidad for paciente in self.lista_pacientes)
        )

    def comprobar_nombre_medicos(self, nombre):
        return bool(any(nombre == medico.nombre for medico in self.lista_medicos))

    def validar_medico(self):
        while True:
            nombre = (
                validar_nombre("\nIntroduzca el nombre del médico: ").strip().title()
            )
            if any(m.nombre == nombre for m in self.lista_medicos):
                return None
            else:
                return nombre

    def añadir_medico(self, nuevo_medico):
        self.lista_medicos.append(nuevo_medico)

    def añadir_paciente(self, nuevo_paciente):
        self.lista_pacientes.append(nuevo_paciente)

    def validar_paciente(self):
        while True:
            nombre = (
                validar_nombre("\nIntroduzca el nombre del paciente: ").strip().title()
            )
            if any(m.nombre == nombre for m in self.lista_pacientes):
                print("\nYa registrado previamente")
                continue
            else:
                return nombre

    def buscar_paciente_por_nombre(self, nombre):
        for c in self.lista_pacientes:
            if c.nombre == nombre:
                return c

    def buscar_especialista_por_nombre(self, nombre):
        for c in self.lista_medicos:
            if c.nombre == nombre:
                return c

    def buscar_especialista_por_especialidad(self, especialidad):
        lista = []
        for c in self.lista_medicos:
            if c.especialidad == especialidad:
                lista.append(c)
        return lista

    def buscar_paciente_por_historia_clinica(self, historia):
        for c in self.lista_pacientes:
            if c.historia == historia:
                return c

    def mostrar_medicos_ordenados_por_especialidad(self):
        if self.lista_medicos != []:
            self.lista_medicos.sort(key=lambda x: x.especialidad)
            for i, med in enumerate(self.lista_medicos, start=1):
                print(f"{i}. {med}")
            print(f"\nTotal de médicos: {len(self.lista_medicos)}")
        else:
            print("No se han añadido especialistas todavía")

    def mostrar_medicos_ordenados_por_nombre(self):
        if self.lista_medicos != []:
            ordenados = sorted(self.lista_medicos, key=lambda x: x.nombre)
            for i, med in enumerate(ordenados, start=1):
                print(f"{i}. {med}")
            print(f"\nTotal de especialistas: {len(self.lista_medicos)}")
        else:
            print("No se han añadido especialistas todavía")

    def mostrar_pacientes_ordenados_por_nombre(self):
        if self.lista_pacientes != []:
            ordenados = sorted(self.lista_pacientes, key=lambda x: x.nombre)
            for i, pac in enumerate(ordenados, start=1):
                print(f"{i}. {pac}")
            print(
                f"\nTotal de pacientes en la base de datos: {len(self.lista_pacientes)}"
            )
        else:
            print("No se han añadido pacientes todavía")

    def mostrar_pacientes_ordenados_por_especialidad(self):
        if self.lista_pacientes != []:
            ordenados = sorted(self.lista_pacientes, key=lambda x: x.devolver_tipo())
            for i, pac in enumerate(ordenados, start=1):
                print(f"{i}. {pac}")
            print(
                f"\nTotal de pacientes en la base de datos: {len(self.lista_pacientes)}"
            )
        else:
            print("No se han añadido pacientes todavía")

    def descargar_datos(self):
        lista_medicos = []
        lista_pacientes = []
        try:
            with open("Datos_hospital.json", "r", encoding="utf-8-sig") as archivo:
                datos_descargados = json.load(archivo)
                for d in datos_descargados:
                    if d["Tipo"] == "Medico":
                        medico = Medico(d["nombre"], d["especialidad"])
                        lista_medicos.append(medico)
                    elif d["Tipo"] == "Asp":
                        aspirante = Asp(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                        )
                        lista_pacientes.append(aspirante)
                    elif d["Tipo"] == "PGM":
                        anual = PGM(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "PC":
                        anual = PC(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "PH":
                        anual = PH(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "PT":
                        anual = PT(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "NC":
                        anual = NC(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "Buzo":
                        anual = Buzo(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "PB":
                        anual = PB(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "Nav":
                        anual = Nav(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    elif d["Tipo"] == "TMA":
                        anual = TMA(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                    else:
                        anual = P_DRON(
                            d["grado_militar"],
                            d["nombre"],
                            d["sexo"],
                            d["edad"],
                            d["carne_de_identidad"],
                            d["direccion"],
                            d["entidad"],
                            d["historia"],
                        )
                        lista_pacientes.append(anual)
                print("\nDatos recuperados correctamente")
                return lista_pacientes, lista_medicos

        except FileNotFoundError:
            print("\nNo existen datos previos. Se creará una nueva base de datos")
            return lista_pacientes, lista_medicos

        except ValueError, TypeError, KeyError:
            print("\nDatos corruptos. Se creará una nueva base de datos")
            shutil.copy("Datos_hospital.json", "Datos.back")
            print("\nSe guardó una copia de seguridad en Datos.back")
            return lista_pacientes, lista_medicos

    def mostrar_resumen(self):
        print("\n_____RESUMEN______")
        print(f"\n{self.nombre}\n")
        print("Lista de médicos contratados")
        print("__________________________\n")
        self.mostrar_medicos_ordenados_por_especialidad()
        print()
        print("\nLista de pacientes")
        print("____________________")
        self.mostrar_pacientes_ordenados_por_nombre()

    def modificar_nombre(self, centro, paciente, nuevo_nombre):
        repetido = self.comprobar_nombre_paciente(nuevo_nombre)
        if not repetido:
            paciente.nombre = nuevo_nombre
            guardar_datos(centro)
            return True
        return False

    def modificar_entidad(self, centro, paciente, nuevo_entidad):
        paciente.entidad = nuevo_entidad
        guardar_datos(centro)
        return True

    def modificar_especialidad_medica(self, centro, medico, nueva_especialidad):
        medico.especialidad = nueva_especialidad
        guardar_datos(centro)
        return True

    def modificar_historia(self, centro, paciente, nueva_historia):
        paciente.historia = nueva_historia
        guardar_datos(centro)
        return True

    def modificar_ci(self, centro, paciente, nuevo_ci):
        paciente.ci = nuevo_ci
        guardar_datos(centro)
        return True

    def modificar_grado(self, centro, paciente, nuevo_grado):
        paciente.grado_militar = nuevo_grado
        guardar_datos(centro)
        return True

    def modificar_direccion(self, centro, paciente, nueva_direccion):
        paciente.direccion = nueva_direccion
        guardar_datos(centro)
        return True

    def eliminar_pacientes(self, retorno, centro):
        if retorno:
            self.lista_pacientes.clear()
            guardar_datos(centro)
            return True
        return False

    def eliminar_paciente_por_nombre(self, contacto, retorno, centro):
        if retorno:
            self.lista_pacientes.remove(contacto)
            guardar_datos(centro)
            return True
        return False

    def eliminar_especialista_por_nombre(self, contacto, retorno, centro):
        if retorno:
            self.lista_medicos.remove(contacto)
            guardar_datos(centro)
            return True
        return False
