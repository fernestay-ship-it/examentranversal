
planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
}

def leer_opcion():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")
     
        try:
            opcion = int(input("ingrese opcion: "))
            if opcion >= 1 and opcion <=6:
                return opcion
            else:
                print("debe seleccionar una opcion valida")
                
        except ValueError:
            print("debe seleccionar una opcion valida")
        
def buscar_codigo(codigo):
    if codigo.upper() in planes:
        return True
    else:
        return False


def cupos_tipo(tipo):
    total = 0
    for cod in planes:
        if planes[cod][1].upper() == tipo.upper():
            total += inscripciones[cod][1]
            print(f"el total de unidades es: {total}")

def busqueda_precio(p_min, p_max):
    resultado = []
    for cod in inscripciones:
        precio = inscripciones[cod][0]
        cupos = inscripciones[cod][1]
        if precio >= p_min and precio <= p_max and cupos > 0:
            nombreplan = planes[cod][0]
            resultado.append([inscripciones])
    print(f"{nombreplan}--{cod} {nombreplan}--{cod} {nombreplan}--{cod}") 
        

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        inscripciones[codigo.upper()][0] = nuevo_precio
        return True
    else:
        return False
    
def eliminar_plan(codigo):
    if buscar_codigo(codigo):
        del planes[codigo.upper()]
        del inscripciones[codigo.upper()]
        return True
    else:
        return False

while True:
    opcion = leer_opcion()

    if opcion == 1:
        t = input("ingrese el tipo de plan a consultar: (Mensual/Trimestral/Anual)").lower()
        cupos_tipo(t) 

    elif opcion == 2:
        while True:
            try:
                p_mini  = int(input("Ingrese el precio minimo: "))
                p_maxi  = int(input("ingrese el precio maximo: "))
                break
            except ValueError:
                print("!")
                print("Debe ingresar valores enteros.")
        busqueda_precio(p_mini, p_maxi)

    elif opcion == 3:
        while True:
            cod = input("ingrese codigo de precio:")
            try:
                nuevo_precio = int(input("Actualizar precio: "))
                if actualizar_precio(cod, nuevo_precio):
                    print("Precio actualizado") 
                else:
                    print("El código no existe")
            except ValueError:
                print("solo se admiten numeros enteros")
            rest = input("deseas actualizar otro precio? (S/N): ")
            if rest.lower() == "n":
                break
    elif opcion == 5:
        cod = input("ingrese el codigo a eliminar")
        if eliminar_plan(cod):
            print("plan eliminado")
        else:
            print("el codigo no existe")
    elif opcion== 6:
        print("Programa finalizado")
        break