def leer_opcion():
    """Lee y valida la opción del menú principal."""
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


# Opción 1
def cupos_tipo(tipo, planes, inscripciones):
    tipo = tipo.strip().lower()
    total_cupos = 0
    
    for codigo, datos_plan in planes.items():
        # El tipo está en la posición 1 de la lista de planes
        if datos_plan[1].lower() == tipo:
            total_cupos += inscripciones[codigo][1]
            
    print(f"El total de cupos disponibles es: {total_cupos}")

# Opción 2
def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultados = []
    
    for codigo, datos_plan in planes.items():
        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]
        
        if p_min <= precio <= p_max and cupos > 0:
            nombre_plan = datos_plan[0]
            resultados.append(f"'{nombre_plan}--{codigo}'")
            
    if resultados:
        resultados.sort()
        print(f"Los planes encontrados son: [{', '.join(resultados)}]")
    else:
        print("No hay planes en ese rango de precios.")

# Opción 3
def buscar_codigo(codigo, planes):
    # Retorna True si el código (sin distinguir mayúsculas/minúsculas) existe
    codigo_buscar = codigo.strip().upper()
    for cod in planes.keys():
        if cod.upper() == codigo_buscar:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, inscripciones, planes):
    if buscar_codigo(codigo, planes):
        # Buscamos la llave original para actualizar correctamente
        codigo_buscar = codigo.strip().upper()
        for cod in inscripciones.keys():
            if cod.upper() == codigo_buscar:
                inscripciones[cod][0] = nuevo_precio
                return True
    return False

# Opción 4 - Funciones de Validación Independientes
def validar_codigo(codigo, planes):
    if not codigo or codigo.isspace():
        return False
    return not buscar_codigo(codigo, planes)

def validar_nombre(nombre):
    return not (not nombre or nombre.isspace())

def validar_tipo(tipo):
    return tipo.strip().lower() in ['mensual', 'trimestral', 'anual']

def validar_duracion(duracion):
    try:
        return int(duracion) > 0
    except ValueError:
        return False

def validar_s_n(valor):
    return valor.strip().lower() in ['s', 'n']

def validar_horario(horario):
    return not (not horario or horario.isspace())

def validar_precio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False

def validar_cupos(cupos):
    try:
        return int(cupos) >= 0
    except ValueError:
        return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
    cod_upper = codigo.strip().upper()
    acc_piscina_bool = True if acceso_piscina.strip().lower() == 's' else False
    inc_clases_bool = True if incluye_clases.strip().lower() == 's' else False
    
    if buscar_codigo(cod_upper, planes):
        return False
        
    planes[cod_upper] = [
        nombre.strip(), 
        tipo.strip().lower(), 
        int(duracion), 
        acc_piscina_bool, 
        inc_clases_bool, 
        horario.strip()
    ]
    inscripciones[cod_upper] = [int(precio), int(cupos)]
    return True

# Opción 5
def eliminar_plan(codigo, planes, inscripciones):
    if buscar_codigo(codigo, planes):
        codigo_buscar = codigo.strip().upper()
        # Encontramos la llave exacta y la eliminamos de ambos diccionarios
        for cod in list(planes.keys()):
            if cod.upper() == codigo_buscar:
                del planes[cod]
                del inscripciones[cod]
                return True
    return False


# --- 3. PROGRAMA PRINCIPAL ---

def main():
    # Diccionarios 
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
    }
    
    inscripciones = {
        'F001': [14990, 20],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15]
    }

    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("====================================")
        
        opcion = leer_opcion()
        print() # Salto de línea estético
        
        if opcion == 1:
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo, planes, inscripciones)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= p_min:
                        break
                    else:
                        print("Debe ingresar valores enteros válidos (mínimo >= 0, máximo >= mínimo).")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, planes, inscripciones)
            
        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del plan: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio <= 0:
                        print("El precio debe ser un número entero positivo.")
                        continue
                        
                    exito = actualizar_precio(codigo, nuevo_precio, inscripciones, planes)
                    if exito:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                        
                except ValueError:
                    print("El precio debe ser un número entero.")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp != 's':
                    break
                    
        elif opcion == 4:
            codigo = input("Ingrese código del plan: ")
            if not validar_codigo(codigo, planes):
                print("Error: Código inválido o ya existe.")
                continue
                
            nombre = input("Ingrese nombre del plan: ")
            if not validar_nombre(nombre):
                print("Error: El nombre no puede estar vacío.")
                continue
                
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
            if not validar_tipo(tipo):
                print("Error: Tipo de plan no válido.")
                continue
                
            duracion = input("Ingrese duración (meses): ")
            if not validar_duracion(duracion):
                print("Error: La duración debe ser un número entero mayor a cero.")
                continue
                
            acceso = input("¿Incluye acceso a piscina? (s/n): ")
            if not validar_s_n(acceso):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            clases = input("¿Incluye clases grupales? (s/n): ")
            if not validar_s_n(clases):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            horario = input("Ingrese horario: ")
            if not validar_horario(horario):
                print("Error: El horario no puede estar vacío.")
                continue
                
            precio = input("Ingrese precio: ")
            if not validar_precio(precio):
                print("Error: El precio debe ser un número entero mayor a cero.")
                continue
                
            cupos = input("Ingrese cupos: ")
            if not validar_cupos(cupos):
                print("Error: Los cupos deben ser un número entero mayor o igual a cero.")
                continue
                
            # Si todas las validaciones pasan, se agrega el plan
            if agregar_plan(codigo, nombre, tipo, duracion, acceso, clases, horario, precio, cupos, planes, inscripciones):
                print("Plan agregado")
            else:
                print("El código ya existe")
                
        elif opcion == 5:
            codigo = input("Ingrese código del plan a eliminar: ")
            if eliminar_plan(codigo, planes, inscripciones):
                print("Plan eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break

if __name__ == "__main__":
    main()