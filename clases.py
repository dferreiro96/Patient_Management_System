from utilidades import validar_nombre


class Paciente:
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        self.grado_militar = grado_militar
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.entidad = entidad

    def devolver_tipo(self):
        tipo = self.__class__.__name__
        return tipo
    
    def mostrar_info(self):
        return self.nombre
    
    def __str__(self):
        return f"Paciente: {self.grado_militar} {self.nombre}, {self.sexo}, {self.edad}, {self.entidad}"

class Buzo(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)

class Piloto(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)
        
class Nc(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)
        
class Pb(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)

class Pgm(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)

class Pdron(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)
        
class Tma(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)        
        
class Nav(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
        super().__init__(grado_militar, nombre, sexo, edad, entidad)        
        
class Medico:
    def __init__(self, grado_militar, nombre, especialidad):
        
        self.grado_militar = grado_militar
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"Dr(a): {self.grado_militar} {self.nombre}, {self.especialidad}"
    

class Hospital:
    def __init__(self, nombre):

        self.nombre = nombre
        self.lista_pacientes = []
        self.lista_medicos = []

    def validar_medico(self):
        while True:
            nombre = validar_nombre("\nIntroduzca el nombre del médico: ")
            if any(m.nombre == nombre for m in self.lista_pacientes):
                print("\nYa registrado previamente")
            else:
                return nombre

    def añadir_medico(self, nuevo_medico):
        self.lista_pacientes.append(nuevo_medico)
        

    def añadir_paciente(self, nuevo_paciente):
        self.lista_pacientes.append(nuevo_paciente)
        

    def validar_paciente(self):
        while True:
            nombre = validar_nombre("\nIntroduzca el nombre del paciente: ")
            if any(m.nombre == nombre for m in self.lista_pacientes):
                print("\nYa registrado previamente")
            else:
                return nombre

    def extraer_medicos_de_lista_pacientes(self):
        if not self.lista_pacientes:
            return []
        else:
            lista_de_medicos = []
            for esc in self.lista_pacientes:
                if isinstance(esc, Medico):
                    lista_de_medicos.append(esc)
            return lista_de_medicos

    def extraer_pacientes_de_lista_pacientes(self):
        lista_de_pacientes = []
        for esc in self.lista_pacientes:
            if isinstance(esc, Paciente):
                lista_de_pacientes.append(esc)
        return lista_de_pacientes

    def mostrar_medico_ordenados_por_especialidad(self):
        lista_medicos = self.extraer_medicos_de_lista_pacientes()
        if not lista_medicos:
            print("\nNo se han contratado médicos todavía\n")
        else:
            lista_medicos.sort(key=lambda x: x.especialidad)
            for i, med in enumerate(lista_medicos, start=1):
                print(f"{i}. Nombre: {med.nombre} --- Especialidad: {med.especialidad}")
            print(f"\nTotal de médicos contratados: {len(lista_medicos)}")

    def lista_de_medicos(self):
        print("\n_____RESUMEN DE MÉDICOS______")
        print(f"\nHOSPITAL {self.nombre}\n")
        self.mostrar_medico_ordenados_por_especialidad()

    def mostrar_pacientes_ordenados_por_nombre(self):
        lista_pacientes = self.extraer_pacientes_de_lista_pacientes()
        if not lista_pacientes:
            print("\nNo se han ingresado pacientes todavía\n")
        else:
            ordenados = sorted(lista_pacientes, key=lambda x: x.nombre)
            for i, pac in enumerate(ordenados, start=1):
                print(
                    f"{i}. Nombre: {pac.nombre} - Edad: {pac.edad} años - Motivo de consulta: {pac.enfermedad} - Médico asignado: {pac.medico_asignado}"
                )
            print(f"\nTotal de pacientes ingresados: {len(lista_pacientes)}")

    def lista_de_pacientes(self):
        print("\n_____RESUMEN DE PACIENTES______")
        print(f"\nHOSPITAL {self.nombre}\n")
        self.mostrar_pacientes_ordenados_por_nombre()

    def mostrar_resumen(self):
        print("\n_____RESUMEN______")
        print(f"\nHOSPITAL {self.nombre}\n")
        print("Lista de médicos contratados")
        print("__________________________\n")
        self.mostrar_medico_ordenados_por_especialidad()
        print()
        print("\nLista de pacientes")
        print("____________________")
        self.mostrar_pacientes_ordenados_por_nombre()
