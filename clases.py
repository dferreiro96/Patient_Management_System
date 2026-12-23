import sqlite3
from datetime import date, datetime

from utilidades import validar_nombre


class Paciente:
    def __init__(
        self,
        idp,
        tipo_de_paciente,
        entidad,
        grado,
        nombre,
        sexo,
        fecha_de_nacimiento,
        direccion,
        carne_de_identidad,
        fecha_de_ingreso,
        historia=None,
        activo=1,
    ):
        self.id = idp
        self.tipo_de_paciente = tipo_de_paciente
        self.entidad = entidad
        self.grado = grado
        self.nombre = nombre
        self.sexo = sexo
        self.fecha_de_nacimiento = fecha_de_nacimiento
        self.direccion = direccion
        self.carne_de_identidad = carne_de_identidad
        self.fecha_de_ingreso = fecha_de_ingreso
        self.historia = historia
        self.activo = activo

    @classmethod
    def desde_fila(cls, fila):
        fecha_nac = (
            datetime.strptime(fila["fecha_de_nacimiento"], "%Y-%m-%d").date()
            if fila["fecha_de_nacimiento"]
            else None
        )
        fecha_ing = (
            datetime.strptime(fila["fecha_de_ingreso"], "%Y-%m-%d").date()
            if fila["fecha_de_ingreso"]
            else None
        )
        return cls(
            idp=fila["id"],
            tipo_de_paciente=fila["tipo_de_paciente"],
            entidad=fila["entidad"],
            grado=fila["grado"],
            nombre=fila["nombre"],
            sexo=fila["sexo"],
            fecha_de_nacimiento=fecha_nac,
            direccion=fila["direccion"],
            carne_de_identidad=fila["carne_de_identidad"],
            fecha_de_ingreso=fecha_ing,
            historia=fila["historia"],
            activo=fila["activo"],
        )

    @staticmethod
    def fecha_nacimiento_desde_carne(carne: str) -> date:
        if not (isinstance(carne, str) and len(carne) == 11 and carne.isdigit()):
            raise ValueError("Introduzca el número de identidad de 11 dígitos")

        yy = int(carne[0:2])
        mes = int(carne[2:4])
        dia = int(carne[4:6])

        hoy = date.today()
        siglo_actual = (hoy.year // 100) * 100
        año = siglo_actual + yy
        if año > hoy.year:
            año -= 100

        try:
            fecha = date(año, mes, dia)
        except ValueError:
            raise ValueError("Fecha de nacimiento inválida")

        if fecha > hoy:
            raise ValueError("La fecha de nacimiento no puede ser futura")

        return fecha

    @property
    def edad(self):
        if not self.fecha_de_nacimiento:
            return None
        hoy = date.today()
        edad = hoy.year - self.fecha_de_nacimiento.year
        if (hoy.month, hoy.day) < (
            self.fecha_de_nacimiento.month,
            self.fecha_de_nacimiento.day,
        ):
            edad -= 1
        return edad

    def mostrar_info(self):
        return self.nombre

    def __str__(self):
        historia_a_mostrar = self.historia if self.historia != None else "Aspirante"
        return f"Paciente {self.tipo_de_paciente:<9} | Grado: {self.grado:<9} | Nombre: {self.nombre:<10} | Sexo {self.sexo:<1} | {self.edad:<2} años de edad | Entidad: {self.entidad:<8} | Historia clínica: {historia_a_mostrar:<6}"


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
        self.conexion = sqlite3.connect("Hospital.db")
        self.conexion.row_factory = sqlite3.Row
        self.cursor = self.conexion.cursor()
        self.crear_tablas()

    def crear_tablas(self):
        self.crear_tabla_pacientes()
        self.crear_indice_historia_activa()
        self.crear_tabla_medicos()

    def crear_tabla_pacientes(self):
        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS Pacientes(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                tipo_de_paciente TEXT NOT NULL,
                                entidad TEXT NOT NULL,
                                grado TEXT NOT NULL,
                                nombre TEXT NOT NULL,
                                sexo TEXT NOT NULL,
                                fecha_de_nacimiento TEXT NOT NULL,
                                direccion TEXT NOT NULL,
                                carne_de_identidad TEXT UNIQUE NOT NULL,
                                fecha_de_ingreso TEXT NOT NULL,
                                historia TEXT,
                                activo INTEGER NOT NULL DEFAULT 1
                                
                            )
                            """)

    def crear_indice_historia_activa(self):
        self.cursor.execute("""
                            CREATE UNIQUE INDEX IF NOT EXISTS idx_historia_activa
                            ON Pacientes(historia)
                            WHERE activo = 1
                            """)
        self.conexion.commit()

    def crear_tabla_medicos(self):
        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS Especialistas(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                nombre TEXT NOT NULL,
                                especialidad TEXT NOT NULL
                            )
                            """)

    def guardar_pacientes_en_db(self, paciente):
        try:
            self.cursor.execute(
                """
                                INSERT INTO Pacientes(
                                    tipo_de_paciente,
                                    entidad,
                                    grado,
                                    nombre,
                                    sexo,
                                    fecha_de_nacimiento,
                                    direccion,
                                    carne_de_identidad,
                                    fecha_de_ingreso,
                                    historia
                                    ) VALUES (?,?,?,?,?,?,?,?,?,?)
                                
                                """,
                (
                    paciente.tipo_de_paciente,
                    paciente.entidad,
                    paciente.grado,
                    paciente.nombre,
                    paciente.sexo,
                    paciente.fecha_de_nacimiento,
                    paciente.direccion,
                    paciente.carne_de_identidad,
                    paciente.fecha_de_ingreso,
                    paciente.historia,
                ),
            )
            self.conexion.commit()
            return True
        except sqlite3.IntegrityError as e:
            self.conexion.rollback()
            error = str(e)
            if "identidad" in error:
                return False, "\nYa existe un paciente con ese carné de identidad"
            elif "historia" in error:
                return False, "\nYa existe un paciente con ese número de HC"
            else:
                return False, f"\nError de integridad en la base de datos: {error}"

    def descargar_datos_de_pacientes(self):
        self.cursor.execute("SELECT * FROM Pacientes ORDER BY nombre ASC")
        filas = self.cursor.fetchall()
        return [self.reconstruir_pacientes(fila) for fila in filas]

    def comprobar_si_ci_repetido(self, ci):
        self.cursor.execute(
            "SELECT 1 FROM Pacientes WHERE carne_de_identidad = ? LIMIT 1", (ci,)
        )
        return self.cursor.fetchone() is not None

    def reconstruir_pacientes(self, fila):
        if "Asp" in fila["tipo_de_paciente"]:
            historia = None
        idp = fila["id"]
        historia = fila["historia"]
        tipo_de_paciente = fila["tipo_de_paciente"]
        entidad = fila["entidad"]
        grado = fila["grado"]
        nombre = fila["nombre"]
        sexo = fila["sexo"]
        edad = fila["edad"]
        carne_id = fila["carne_de_identidad"]
        direccion = fila["direccion"]
        paciente = Paciente(
            tipo_de_paciente,
            entidad,
            grado,
            nombre,
            sexo,
            edad,
            carne_id,
            direccion,
            historia,
            idp,
        )
        return paciente

    def comprobar_nombre_paciente(self, nombre):
        self.cursor.execute(
            "SELECT 1 FROM Pacientes WHERE nombre = ? LIMIT 1", (nombre,)
        )
        return self.cursor.fetchone() is not None

    def comprobar_historia_clinica(self, historia):
        self.cursor.execute(
            "SELECT 1 FROM Pacientes WHERE historia = ? LIMIT 1", (historia,)
        )
        return self.cursor.fetchone() is not None

    def comprobar_carne_de_identidad(self, ci):
        return bool(
            any(ci == paciente.carne_de_identidad for paciente in self.lista_pacientes)
        )

    def comprobar_nombre_medicos(self, nombre):
        return bool(any(nombre == medico.nombre for medico in self.lista_medicos))

    def comprobar_si_hay_datos_en_la_bd_pacientes(self):
        self.cursor.execute("SELECT COUNT(*) FROM Pacientes")
        pacientes = self.cursor.fetchone()[0]
        return pacientes

    def validar_medico(self):
        while True:
            nombre = (
                validar_nombre("\nIntroduzca el nombre del médico: ").strip().title()
            )
            if any(m.nombre == nombre for m in self.lista_medicos):
                return None
            else:
                return nombre

    def validar_paciente(self, nombre):
        self.cursor.execute(
            "SELECT 1 FROM Pacientes WHERE nombre = ? LIMIT 1", (nombre,)
        )
        return self.cursor.fetchone() is not None

    def buscar_paciente_por_nombre(self, nombre):
        self.cursor.execute(
            "SELECT * FROM Pacientes WHERE nombre LIKE ? ORDER BY nombre ASC",
            (f"%{nombre}%",),
        )
        filas = self.cursor.fetchall()
        return [self.reconstruir_pacientes(fila) for fila in filas]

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
        self.cursor.execute(
            "SELECT * FROM Pacientes WHERE historia = ? LIMIT 1", (historia,)
        )
        fila = self.cursor.fetchone()
        if fila == None:
            return None
        return self.reconstruir_pacientes(fila)

    def buscar_paciente_por_ci(self, ci):
        self.cursor.execute(
            "SELECT * FROM Pacientes WHERE carne_de_identidad = ? LIMIT 1", (ci,)
        )
        fila = self.cursor.fetchone()
        if fila:
            return self.reconstruir_pacientes(fila)
        return None

    def mostrar_medicos_ordenados_por_especialidad(self):
        self.lista_medicos.sort(key=lambda x: x.especialidad)
        for i, med in enumerate(self.lista_medicos, start=1):
            print(f"{i}. {med}")
        print(f"\nTotal de especialistas: {len(self.lista_medicos)}")

    def mostrar_medicos_ordenados_por_nombre(self):
        ordenados = sorted(self.lista_medicos, key=lambda x: x.nombre)
        for i, med in enumerate(ordenados, start=1):
            print(f"{i}. {med}")
        print(f"\nTotal de especialistas: {len(self.lista_medicos)}")

    def mostrar_pacientes_ordenados_por_nombre(self):
        cantidad_de_pacientes = self.comprobar_si_hay_datos_en_la_bd_pacientes()
        self.cursor.execute("SELECT * FROM Pacientes ORDER BY nombre ASC")
        ordenados = self.cursor.fetchall()
        pacientes = [self.reconstruir_pacientes(fila) for fila in ordenados]
        print()
        for i, pac in enumerate(pacientes, start=1):
            print(f"{i}. {pac}")
        print(f"\nTotal de pacientes en la base de datos: {cantidad_de_pacientes}")

    def mostrar_pacientes_ordenados_por_especialidad(self):
        cantidad_de_pacientes = self.comprobar_si_hay_datos_en_la_bd_pacientes()
        self.cursor.execute("SELECT * FROM Pacientes ORDER BY tipo_de_paciente ASC")
        ordenados = self.cursor.fetchall()
        pacientes = [self.reconstruir_pacientes(fila) for fila in ordenados]
        print()
        for i, pac in enumerate(pacientes, start=1):
            print(f"{i}. {pac}")
        print(f"\nTotal de pacientes en la base de datos: {cantidad_de_pacientes}")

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
        return True

    def modificar_nombre(self, paciente, nuevo_nombre):
        from lógica import confirmar_añadir_nombre_repetido

        repetido = self.comprobar_nombre_paciente(nuevo_nombre)
        if repetido:
            confirmacion = confirmar_añadir_nombre_repetido(nuevo_nombre)
            if confirmacion:
                self.cursor.execute(
                    "UPDATE Pacientes SET nombre = ? WHERE id = ?",
                    (nuevo_nombre, paciente.id),
                )
                self.conexion.commit()
                return True
            return False
        self.cursor.execute(
            "UPDATE Pacientes SET nombre = ? WHERE id = ?", (nuevo_nombre, paciente.id)
        )
        self.conexion.commit()
        return True

    def modificar_historia(self, paciente, nueva_historia):
        from lógica import historia_repetida

        repetido = self.comprobar_historia_clinica(nueva_historia)
        if repetido:
            historia_repetida(nueva_historia)
            return False
        self.cursor.execute(
            "UPDATE Pacientes SET historia = ? WHERE id = ?",
            (nueva_historia, paciente.id),
        )
        self.conexion.commit()
        return True

    def modificar_entidad(self, centro, paciente, nuevo_entidad):
        paciente.entidad = nuevo_entidad
        # guardar_datos(centro)
        return True

    def modificar_especialidad_medica(self, centro, medico, nueva_especialidad):
        medico.especialidad = nueva_especialidad
        # guardar_datos(centro)
        return True

    def modificar_ci(self, centro, paciente, nuevo_ci):
        paciente.carne_de_identidad = nuevo_ci
        # guardar_datos(centro)
        return True

    def modificar_grado(self, centro, paciente, nuevo_grado):
        paciente.grado = nuevo_grado
        # guardar_datos(centro)
        return True

    def modificar_direccion(self, centro, paciente, nueva_direccion):
        paciente.direccion = nueva_direccion
        # guardar_datos(centro)
        return True

    def eliminar_pacientes(self, retorno, centro):
        if retorno:
            self.lista_pacientes.clear()
            # guardar_datos(centro)
            return True
        return False

    def eliminar_paciente_por_nombre(self, contacto, retorno, centro):
        if retorno:
            self.lista_pacientes.remove(contacto)
            # guardar_datos(centro)
            return True
        return False

    def eliminar_especialista_por_nombre(self, contacto, retorno, centro):
        if retorno:
            self.lista_medicos.remove(contacto)
            # guardar_datos(centro)
            return True
        return False
