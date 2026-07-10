
def leer_opcion():
    while True:
        print('''   Menu principal GameHub

              1. Stock por plataforma
              2. Búsqueda de juegos por rango de precio
              3. Actualizar precio de juego
              4. Agregar juego
              5. Eliminar juego
              6. Salir''')
        
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion <= 0 or opcion > 6:
                print("Debe seleccionar una opción válida")
            else:
                return opcion
        except ValueError:
            print("Debe ingresar un número válido")
            opcion = leer_opcion()
        

def unidades_tipo(stock_buscado, diccionario_inventario, diccionario_juegos):
    stock_buscado = stock_buscado.strip().lower()
    cantidad = 0
    for codigo, datos in diccionario_inventario.items():
        if stock_buscado == datos[1]:
            cantidad += diccionario_juegos[codigo][1]
    print(f"Cantidad disponible en el stock {stock_buscado}: {cantidad}")


def busqueda_precio(p_min, p_max, diccionario_inventario, diccionario_juegos):
    lista = []
    for codigo, datos in diccionario_juegos.items():
        precio, stock = datos
        if p_min <= precio <= p_max and stock > 0:
            lista.append(f"{diccionario_inventario[codigo][0]} -- {codigo}")
    if lista:
        for item in sorted(lista):
            print(item)
    else:
        print("No hay juegos en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio, diccionario_inventario):
    codigo = codigo.strip().upper()
    if codigo in diccionario_inventario:
        if nuevo_precio > 0:
            diccionario_inventario[codigo][0] = nuevo_precio
            print("Precio actualizado ¿Desea actualizar otro precio (s/n)")
        else:
            print("Precio inválido")
    else:
        print("El código no existe")


def agregar_juego(codigo, datos_item, precio, stock, diccionario_inventario, diccionario_juegos):
    codigo = codigo.strip().upper()
    if codigo in diccionario_inventario:
        print("El código ya existe")
    else:
        diccionario_inventario[codigo] = datos_item
        diccionario_juegos[codigo] = [precio, stock]
        print("Juego agregado")


def eliminar_juego(codigo, diccionario_inventario, diccionario_juegos):
    codigo = codigo.strip().upper()
    if codigo in diccionario_inventario:
        del diccionario_inventario[codigo]
        del diccionario_juegos[codigo]
        return True
    return False


juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
    'NovaStudio'],

    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
    'BrightWorks'],

    'G003': [
        'Sky Legends', 'PS5', 'aventura', 'T', True,
    'OrionGames'],

    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
    'VelocityLab'],

    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
    'GreenSeed'],
    
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
    'IronGate'], }

    
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2], }


while True:
    opcion = leer_opcion()

    if opcion == 1:
        tipo = input("Ingrese nombre de plataforma a buscar:")
        unidades_tipo(tipo, inventario, juegos)

    elif opcion == 2:
        try:
            p_min = int(input("Precio mínimo: "))
            p_max = int(input("Precio máximo: "))
            if p_min < 0 or p_min > p_max:
                print("No hay juegos en ese rango de precios.")
            else:
                busqueda_precio(p_min, p_max, inventario, juegos)
        except ValueError:
            print("Debe ingresar valores enteros")


    elif opcion == 3:
        buscar_codigo = input("Código que desea actualizar: ")
        try:
            nuevo_precio = int(input("Precio actualizado: "))
            actualizar_precio(codigo, nuevo_precio, juegos)
        except ValueError:
            print("El código no existe, ingresar un número válido")


    elif opcion == 4:
        codigo = input("Codigo: ")
        Titulo = input("Titulo: ")
        plataforma = input("plataforma: ")
        Genero = input("Genero: ")
        Clasificacion = input("Clasificacion: ")
        Multiplayer = input("Multiplayer(s/n): ")
        Editor = input("Editor: ")
        Precio = input("Precio: ")
        Stock = input("Stock: ")
        print("Juego agregado")

        try:
            precio = int(input("Precio: "))
            stock = int(input("Cantidad: "))
            datos_inventario = [codigo, Titulo, plataforma, Genero, Clasificacion, Multiplayer, Editor, precio, Stock]
            agregar_juego(codigo, datos_inventario, precio, stock, inventario, juegos)
        except ValueError:
            print("EL codigo ya existe o debe ingresar números entero valido")


    elif opcion == 5:
        codigo = input("Código a eliminar: ")
        buscar_codigo
        if eliminar_juego(codigo, inventario, juegos):
            print("juego eliminado")
        else:
            print("El código no existe")


    elif opcion == 6:
        print("Programa finalizado.")
        break