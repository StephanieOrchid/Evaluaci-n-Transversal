
# Diccionarios iniciales
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def stock_plataforma(plataforma_buscada, juegos_dict, inventario_dict):
    total_stock = 0
    plataforma_buscada = plataforma_buscada.lower()
    for codigo_juego, datos_juego in juegos_dict.items():
        if datos_juego[1].lower() == plataforma_buscada:
            if codigo_juego in inventario_dict:
                total_stock += inventario_dict[codigo_juego][1] # stock es el segundo elemento
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max, juegos_dict, inventario_dict):
    juegos_encontrados = []
    for codigo_juego, datos_inventario in inventario_dict.items():
        precio = datos_inventario[0]
        stock = datos_inventario[1]
        if p_min <= precio <= p_max and stock > 0:
            if codigo_juego in juegos_dict:
                titulo = juegos_dict[codigo_juego][0]
                juegos_encontrados.append(f"{titulo}--{codigo_juego}")
    
    if juegos_encontrados:
        juegos_encontrados.sort()
        print("Los juegos encontrados son:", juegos_encontrados)
    else:
        print("No hay juegos en ese rango de precios.")


def buscar_codigo(codigo, juegos_dict):
    return codigo.upper() in juegos_dict


def actualizar_precio(codigo, nuevo_precio, juegos_dict, inventario_dict):
    if buscar_codigo(codigo, juegos_dict):
        inventario_dict[codigo.upper()][0] = nuevo_precio
        return True
    return False


def validar_codigo(codigo, juegos_dict):
    return bool(codigo.strip()) and codigo.upper() not in juegos_dict

def validar_texto_no_vacio(texto):
    return bool(texto.strip())

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ['s', 'n']

def validar_precio(precio):
    return isinstance(precio, int) and precio > 0

def validar_stock(stock):
    return isinstance(stock, int) and stock >= 0


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, juegos_dict, inventario_dict):
    if validar_codigo(codigo, juegos_dict):
        juegos_dict[codigo.upper()] = [titulo, plataforma, genero, clasificacion.upper(), multiplayer.lower() == 's', editor]
        inventario_dict[codigo.upper()] = [precio, stock]
        return True
    return False


def eliminar_juego(codigo, juegos_dict, inventario_dict):
    codigo = codigo.upper()
    if buscar_codigo(codigo, juegos_dict):
        del juegos_dict[codigo]
        del inventario_dict[codigo]
        return True
    return False


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

def main():
    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma, juegos, inventario)
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Los precios deben ser mayores o iguales a cero y el precio mínimo no puede ser mayor que el precio máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, juegos, inventario)
        elif opcion == 3:
            while True:
                codigo_juego = input("Ingrese código del juego: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        if actualizar_precio(codigo_juego, nuevo_precio, juegos, inventario):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                        
                        respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
                        if respuesta.lower() == 'n':
                            break
                    else:
                        print("El precio debe ser un número entero mayor que cero.")
                except ValueError:
                    print("Debe ingresar un valor entero para el precio.")
        elif opcion == 4:
            print("\n--- Agregar Nuevo Juego ---")
            codigo = input("Ingrese código del juego: ")
            if not validar_codigo(codigo, juegos):
                print("Error: El código no puede estar vacío o ya existe.")
                continue

            titulo = input("Ingrese título: ")
            if not validar_texto_no_vacio(titulo):
                print("Error: El título no puede estar vacío.")
                continue

            plataforma = input("Ingrese plataforma: ")
            if not validar_texto_no_vacio(plataforma):
                print("Error: La plataforma no puede estar vacía.")
                continue

            genero = input("Ingrese género: ")
            if not validar_texto_no_vacio(genero):
                print("Error: El género no puede estar vacío.")
                continue

            clasificacion = input("Ingrese clasificación (E, T, M): ")
            if not validar_clasificacion(clasificacion):
                print("Error: La clasificación debe ser 'E', 'T' o 'M'.")
                continue

            multiplayer_str = input("¿Es multiplayer? (s/n): ")
            if not validar_multiplayer(multiplayer_str):
                print("Error: La respuesta de multiplayer debe ser 's' o 'n'.")
                continue
            
            try:
                precio = int(input("Ingrese precio: "))
                if not validar_precio(precio):
                    print("Error: El precio debe ser un número entero mayor que cero.")
                    continue
            except ValueError:
                print("Error: El precio debe ser un número entero.")
                continue

            try:
                stock = int(input("Ingrese stock: "))
                if not validar_stock(stock):
                    print("Error: El stock debe ser un número entero mayor o igual a cero.")
                    continue
            except ValueError:
                print("Error: El stock debe ser un número entero.")
                continue
            
            editor = input("Ingrese editor: ")
            if not validar_texto_no_vacio(editor):
                print("Error: El editor no puede estar vacío.")
                continue

            if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer_str, editor, precio, stock, juegos, inventario):
                print("Juego agregado")
            else:
                print("El código ya existe")

        elif opcion == 5:
            codigo_juego = input("Ingrese código del juego a eliminar: ")
            if eliminar_juego(codigo_juego, juegos, inventario):
                print("Juego eliminado")
            else:
                print("El código no existe")
        elif opcion == 6:
            print("Programa finalizado.")
            break

if __name__ == "__main__":
    main()
