def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")    
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        opcion = int(input("Ingrese una opcion(1-6): "))
        try:
            if 1 <= opcion <=6:
                return opcion
            else:
                print("opcion no valida")
        except ValueError:
            print("Debe ingresar valores validos.")
            continue

def buscar_codigo(codigo, peliculas):
    for k in peliculas.keys():
        if codigo == k:
            return True
        else:
            return False
    
def cupos_genero(genero, peliculas, cartelera):
    cupos_totales = 0
    for v in peliculas.values():
        if v[1] == genero:
            cupos_totales += cartelera[1]
    print(cupos_totales)

def busqueda_precio(p_min, p_max, cartelera, peliculas):
    for v in cartelera.values():
        if p_min <= v[0] <= p_max:
            print([peliculas](0))

def actualizar_precio(codigo, nuevo_precio, cartelera, peliculas):
    if buscar_codigo(codigo, peliculas):
        cartelera[0] == nuevo_precio
        return True
    return False

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera):
    if codigo not in peliculas:
        peliculas == [codigo, titulo, genero, duracion, clasificacion, idioma, es_3d]
        cartelera == [precio, cupos]
        return True
    else:
        return False

def eliminar_pelicula(codigo, peliculas, cartelera):
    if buscar_codigo(codigo, peliculas):
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        return True
    else:
        return False

def validacion_codigo(codigo, peliculas):
    if len(codigo.strip()) != " " and codigo not in peliculas:
        return True
    return False
def validacion_titulo(titulo):
    if len(titulo.strip) != " ":
        return True
    return False
def validacion_genero(genero):
    if len(genero.strip) != " ":
        return True
    return False
def validacion_duracion(duracion):
    try:
        if duracion > 0:
            return True
        return False
    except:
        return False
def validacion_clasificacion(clasificacion):
    if clasificacion == ("A", "B", "C"):
        return True
    return False
def validacion_idioma(idioma):
    if len(idioma.strip) != " ":
        return True
    return False
def validacion_3d(es_3d):
    if es_3d == "s":
        return True
    elif es_3d == "n":
        return False
    return False
def validacion_precio(precio):
    try:
        if precio > 0:
            return True
        return False
    except:
        return False
def validacion_cupos(cupos):
    try:
        if cupos >= 0:
            return True
    except:
        return False


#Menu
peliculas = {}

cartelera = {}


while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        genero = input("Ingrese género a consultar: ")
        cupos_genero(genero, peliculas, cartelera)
        print(f"El total de cupos disponibles es:")
    elif opcion == 2:
        while True:
            try:
                p_max = int(input("Ingrese precio máximo: "))
                if p_max >= 0:
                    break
                print("Debe ingresar valores iguales o matores a 0")
            except:
                print("Debe ingresar valores enteros")
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo:"))
                if p_min >= 0 and p_min < p_max:
                    break
                print("Debe ingresar valores iguales o matores a 0")
            except:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_max, p_min, cartelera, peliculas)
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código de película: ")
            nuevo_precio = int(input("Ingrese nuevo precio: "))
            actualizar_precio(codigo, nuevo_precio, cartelera, peliculas)
            if actualizar_precio(codigo, nuevo_precio, cartelera, peliculas):
                print("Precio actualizado")
            elif actualizar_precio(codigo, nuevo_precio, cartelera, peliculas):
                print("El código no existe")
            opcion_otro_precio = input("¿Desea actualizar otro precio (s/n)? ")
            if opcion_otro_precio == "n":
                break
    elif opcion == 4:
        while True:
            codigo = input("Ingrese código de película: ")
            codigo = validacion_codigo(codigo, peliculas)
            if validacion_cupos(codigo):
                break
            else:
                print("Ingrese un codigo valido.")
        while True:
            titulo = input("Ingrese título: ")
            titulo = validacion_titulo(titulo)
            if validacion_titulo(codigo):
                break
            else:
                print("Ingrese un Titulo valido")
        while True:
            genero = input("Ingrese género: ")
            genero = validacion_genero(genero)
            if validacion_genero(genero):
                break
            else:
                print("Ingrese un genero valido")
        while True:
            duracion = int(input("Ingrese duración (minutos): "))
            duracion = validacion_duracion(duracion)
            if validacion_duracion(duracion):
                break
            else:
                print("ingrese una duracion valida")
        while True:
            clasificacion = input("Ingrese clasificación:")
            clasificacion = validacion_clasificacion(clasificacion)
            if validacion_clasificacion(clasificacion):
                break
            else:
                print("ingrese una clasificacion valida")
        while True:
            idioma = input("Ingrese idioma:")
            idioma = validacion_idioma(idioma)
            if validacion_idioma(idioma):
                break
            else:
                print("ingrese un idioma valido")
        while True:
            es_3d = input("¿Es 3D? (s/n): ")
            es_3d = validacion_3d(es_3d)
            if validacion_3d(es_3d):
                break
            else:
                print("responde deacuerdo a lo preguntado")
        while True:
            precio = int(input("Ingrese precio: "))
            precio = validacion_precio(precio)
            if validacion_precio(precio):
                break
            else:
                print("ingrese un precio valido")
        while True:
            cupos = int(input("Ingrese cupos: "))
            cupos = validacion_cupos(cupos)
            if validacion_cupos(cupos):
                break
            else:
                print("ingrese una cantidad de cupos valida")
        agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos)
        if agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera):
            print("Película agregada")
        else:
            print("El código ya existe")
    elif opcion == 5:
        codigo = input("Ingrese codigo de pelicula a eliminar: ")
        eliminar_pelicula(codigo, peliculas, cartelera)
        if eliminar_pelicula(codigo, peliculas, cartelera):
            print("Película eliminada")
        else:
            print("El código no existe")
    else:
        print("Programa finalizado.")
        break

