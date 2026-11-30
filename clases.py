from utilidades import validar_nombre


class Persona:
    def __init__(self, nombre, sexo, edad, entidad, historia = None):
    

class Paciente:
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia = None):
        self.grado_militar = grado_militar
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.entidad = entidad
        self.historia = historia


    def devolver_tipo(self):
        tipo = self.__class__.__name__
        return tipo
    
    def mostrar_info(self):
        return self.nombre
    
    def __str__(self):
        historia_a_mostrar = self.historia if self.historia else "Aspirante"
        return f"Paciente: {self.grado_militar} {self.nombre}, Sexo {self.sexo}, {self.edad} años de edad. Entidad: {self.entidad}. Historia clínica: {historia_a_mostrar}"

class Buzo(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia
    

class PC(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia
        
class PH(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia
        
class PT(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia
        
class NC(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia
        
class PB(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia

class PGM(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia

class P_DRON(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)
        self.historia = historia
        
class TMA(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)      
        self.historia = historia  
        
class Nav(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad, historia):
        super().__init__(grado_militar, nombre, sexo, edad, entidad, historia)   
        self.historia = historia 
         
class Asp(Paciente):
    def __init__(self, grado_militar, nombre, sexo, edad, entidad):
            super().__init__(grado_militar, nombre, sexo, edad, entidad)    

        
class Medico:
    def __init__(self, nombre, especialidad):
        
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"Dr(a): {self.nombre}, {self.especialidad}"
    

class Hospital:
    def __init__(self):

        self.nombre = "CEMAS"
        self.lista_pacientes = []
        self.lista_medicos = []

    def validar_medico(self):
        while True:
            nombre = validar_nombre("\nIntroduzca el nombre del médico: ")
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
            nombre = validar_nombre("\nIntroduzca el nombre del paciente: ") .strip() .title()
            if any(m.nombre == nombre for m in self.lista_pacientes):
                print("\nYa registrado previamente")
                continue
            else:
                return nombre
            
    def comprobar_si_un_paciente_existe(self, nombre):
        for c in self.lista_pacientes:
            if c.nombre == nombre:
                return c
            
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
            print(f"\nTotal de pacientes en la base de datos: {len(self.lista_pacientes)}")
        else:
            print("No se han añadido pacientes todavía")
            
    def mostrar_pacientes_ordenados_por_especialidad(self):
        if self.lista_pacientes != []:
            ordenados = sorted(self.lista_pacientes, key=lambda x: x.devolver_tipo())
            for i, pac in enumerate(ordenados, start=1):
                print(f"{i}. {pac}")
            print(f"\nTotal de pacientes en la base de datos: {len(self.lista_pacientes)}")
        else:
            print("No se han añadido pacientes todavía")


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
