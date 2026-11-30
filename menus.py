def menu_hospitales(lista_de_hospitales):
    lista_de_hospitales.sort(key=lambda x: x.nombre)
    cantidad_de_hospitales_en_la_lista = len(lista_de_hospitales)
    print("\n____Institución Hospitalaria____\n")
    for i, hosp in enumerate(lista_de_hospitales, start=1):
        print(f"{i}. {hosp.nombre}")
    print("-------------------")
    print(f"{cantidad_de_hospitales_en_la_lista + 1}. Salir")


def menu_inicial():
    print("\n____MENU____\n")
    print("1. Añadir paciente.")
    print("2. Buscar paciente.")
    print("3. Mostrar pacientes.")
    print("4. Añadir especialista.")
    print("5. Mostrar especialistas.")
    print("6. Mostrar resumen.")
    print("7. Exportar datos.")
    print("8. Salir")


def menu():
    print("\n____MENU____\n")
    print("1. Contratar médico.")
    print("2. Ingresar paciente")
    print("3. Mostrar relación de médicos contratados")
    print("4. Mostrar relación de pacientes.")
    print("5. Mostrar Resumen.")
    print("6. Cambiar / añadir institución hospitalaria.")
    print("7. Salir")

def menu_agregar_paciente():
    print("\n____SELECCIONE____\n")
    print("1. Aspirante.")
    print("2. Anual.")
    print("3. Salir")
    

def menu_seleccionar_tipo_de_tropas():
    print("\n____Seleccionar grado____\n")
    print("1. Tropas terrestres.")
    print("2. Marina.")
    print("3. Civil.")   
    print("4. Salir")

def menu_grados_terrestres():
    print("\n____Seleccionar grado____\n")
    print("1. Cor.")
    print("2. Tte Cor.")
    print("3. May.")
    print("4. Cap.")
    print("5. 1er Tte.")
    print("6. Tte.")
    print("7. Sub Tte.")
    print("8. SO.")
    print("9. Comb.")
    print("10. Sold.")    
    
    
def menu_grados_armada():
    print("\n____Seleccionar grado____\n")
    print("1. Cap. Navío")
    print("2. Cap. Frag.")
    print("3. Cap. Corb.")
    print("4. Tte. Navío.")
    print("5. Tte. Frag.")
    print("6. Tte. Corb.")
    print("7. Alférez")
    print("8. Marinero.")
    
def menu_escoger_sexo():
    print("\n____Seleccionar sexo____\n")
    print("1. Masculino")
    print("2. Femenino")   
    print("3. Salir")  
  
def menu_tipo_de_paciente():
    print("\n____Seleccionar especialidad____\n")
    print("1. PC.")
    print("2. PH.")
    print("3. PT.")
    print("4. Buzo.")
    print("5. N/C")
    print("6. TMA")
    print("7. Nav.")
    print("8. P.DRON")
    print("9. P/B.")
    print("10. PGM")
    
    
def menu_busqueda_de_pacientes():
    print("\n____Buscar pacientes____\n")
    print("1. Buscar por nombre")
    print("2. Buscar por Historia clínica")
    print("3. Salir")
    
def menu_mostrar_pacientes():
    print("\n____Mostrar pacientes____\n")
    print("1. Ordenados por nombre")
    print("2. Ordenados por especialidad")
    print("3. Salir")