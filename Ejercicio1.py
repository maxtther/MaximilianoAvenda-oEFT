planes = {
    'F001': ['plan basico','mensual',1,False,False,'libre'],
    'F002': ['plan full','mensual',3,True,True,'libre'],
    'F003': ['plan estudiante','trimestral',3,False,True,'tarde'],
    'F004': ['plan senior','trimestral',3,True,False,'mañana'],
    'F005': ['plan anual pro','anual',12,True,True,'libre'],
    'F006': ['plan nocturno','mensual',1,False,True,'noche'],
    }
inscripciones = {
    'F001': [14990,30],
    'F002': [22990,10],
    'F003': [39990,0],
    'F004': [35990,6],
    'F005': [159990,2],
    'F006': [18990,15],
    }

def mostrar_menu():
    print("======MENÚ PRINCIPAL======")
    print("1.- Cupos por tipo de plan")
    print("2.- Busqueda de planes por rango de precio")
    print("3.- Actualizar precio de plan")
    print("4.- Agregar plan")
    print("5.- Eliminar plan")
    print("6.- Salir")
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una de las opciones: "))
            if opcion >= 1 and opcion <=6:
                return opcion
            else:
                raise ValueError
        except ValueError:
            print("Debe seleccionar una opcion valida")
def buscar_codigo(codigo,inscripciones):
    return codigo in inscripciones
def texto_no_vacio(texto):
    return texto.strip() != ("")
def validar_numero_mayor_cero(valor_texto):
    try:
        valor = int(valor_texto)
        return valor > 0
    except ValueError:
        return False
def validar_numero_mayor_igual_cero(valor_texto):
    try:
        valor = int(valor_texto)
        return valor >= 0
    except ValueError:
        return False
def cupos_tipo(tipo,planes,inscripciones):
    stock_cupos = 0
    for codigo, datos in planes.items():
        if datos[0].lower() == tipo.lower():
            stock_cupos = stock_cupos + inscripciones[codigo][1]
    print(f"La cantidad de cupos disponibles por tipo es: {stock_cupos}")
def busqueda_precio(precio_min,precio_max,planes,inscripciones):
    resultados = []
    for codigo,datos in inscripciones.items():
        precio = datos[0]
        stock = datos[1]
        if precio_min<= precio <= precio_max and stock != 0:
            nombre = planes[codigo][0]
            resultados.append(f"{nombre}--{codigo}")
    if len(resultados) == 0:
        print("No hay planes en ese rango de precios")
    else:
        print(f"Plan en el rango de precio: {sorted(resultados)}")

def actualizar_precio(codigo,precio_nuevo,inscripciones):
    if buscar_codigo(codigo,inscripciones):
        inscripciones[codigo][0] = precio_nuevo
    else:
        return False

def eliminar_plan(codigo,planes,inscripciones):
    if buscar_codigo(codigo,inscripciones):
        del planes[codigo]
        del inscripciones[codigo]
        return True
    else:
        return False

def validar_tipo(tipo):
    return tipo.lower() in ("mensual","trimestral","anual")
def validar_respuesta(respuesta):
    return respuesta in ("s","n")
def respuestasn(respuesta):
    if respuesta in ("s"):
        return True
    elif respuesta in ("n"):
        return False
def agregar_plan(codigo,nombre,tipo,duracion,acceso_piscina,incluye_clases,horario,precios,cupos):
    if buscar_codigo(codigo,inscripciones):
        return False
    else:
        planes[codigo] = [nombre,tipo,duracion,acceso_piscina,incluye_clases,horario]
        inscripciones[codigo] = [precios,cupos]
        return True

continuar = True
while continuar:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        plan = input("Ingrese el tipo de plan a consultar (mensual/trimestral/anual): ").lower()
        cupos_tipo(plan,planes,inscripciones)
    elif opcion == 2:
        precio_min = None
        precio_max = None
        while precio_min is None and precio_max is None:
            try:
                precio_min = int(input("Ingrese el precio minimo: "))
                if not validar_numero_mayor_cero(precio_min):
                    raise ValueError
                else:
                    precio_max = int(input("Ingrese el precio maximo: "))
                    if not validar_numero_mayor_cero(precio_max):
                        raise ValueError
            except ValueError:
                print("Debe ingresar un valor entero mayor a cero")
                precio_min = None
                precio_max = None
        busqueda_precio(precio_min,precio_max,planes,inscripciones)
                
    elif opcion == 3:
        repetir = "s"
        while repetir =="s":
            codigo = input("Ingrese el codigo del producto a actualizar: ").upper()
            precio_nuevo = int(input("¿Cual es el nuevo precio que desea agregar?: "))
            actualizar_precio(codigo,precio_nuevo,inscripciones)
            repetir = input("¿Desea agregar otro precio? (s/n): ").lower()
            if not validar_respuesta(repetir):
                print("Respuesta invalida")
        
    elif opcion == 4:
        validar_plan = False
        while validar_plan == False:
            codigo = input("Ingrese el codigo del producto a agregar: ").upper
            if buscar_codigo(codigo,inscripciones):
                print("El codigo ya existe")
                validar_plan = True
            elif not texto_no_vacio(codigo):
                print("El codigo no puede estar vacio")
                validar_plan = True
            else:
                nombre = input("¿Cual es el nombre del plan (plan basico/plan full/plan estudiante/plan senior/plan anual pro/plan nocturno)?: ").lower()
                if not texto_no_vacio(nombre):
                    print("El nombre no puede estar vacio")
                    validar_plan = True
                else:
                    tipo = input("Ingrese la duracion de su plan (mensual/trimestral/anual): ").lower()
                    if not validar_tipo(tipo):
                        print("Tiene que ser una de las duraciones mencionadas")
                        validar_plan = True
                    else:
                        duracion_meses = int(input("Ingrese la duracion del plan en meses: "))
                        if not validar_numero_mayor_cero(duracion_meses):
                            print("El numero debe ser mayor a cero")
                            validar_plan = True
                        else:
                            acceso_piscina = input("¿Incluye piscina? (s/n): ")
                            if not validar_respuesta(acceso_piscina):
                                print("Tiene que ingresar (s/n)")
                                validar_plan = True
                            else:
                                respuestasn(acceso_piscina)
                                incluye_clases = input("¿Incluye clases? (s/n): ")
                                if not validar_respuesta(incluye_clases):
                                    print("Tiene que ingresar (s/n)")
                                    validar_plan = True
                                else:
                                    respuestasn(incluye_clases)
                                    horario = input("Ingrese el horario de su plan(libre/mañana/tarde/noche): ").lower()
                                    if not texto_no_vacio(horario):
                                        print("no tiene que estar vacio")
                                        validar_plan = True
                                    else:
                                        precios = int(input("Ingrese el precio del producto: "))
                                        if not validar_numero_mayor_cero(precio):
                                            print("EL numero debe ser mayor a cero")
                                            validar_plan = True
                                        else:
                                            cupos = int(input("Ingrese los cupos de su plan: "))
                                            if not validar_numero_mayor_igual_cero(cupos):
                                                print("Debe ser un numero mayor o igual a cero")
                                                validar_plan = True
                                            else:
                                                agregar_plan(codigo,nombre,tipo,duracion,acceso_piscina,incluye_clases,horario,precios,cupos)
                                                print("Plan agregado")
                        
                        
        
    elif opcion == 5:
        codigo = input("Ingrese el codigo del plan a eliminar: ").upper()
        if not buscar_codigo(codigo,inscripciones):
            print("El codigo no existe")
        else:
            eliminar_plan(codigo,planes,inscripciones)
            print("Plan eliminado")
    elif opcion == 6:
        print("Programa Finalizado.")
        continuar = False

        
        
