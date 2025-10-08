from .entrada import leer_entero, leer_nombre, normalizar_nombre, ascii_a_mayus
from .validar import validar_genero, validar_legajo, validar_estado, validar_nota
from . import datos

def buscar_legajo(numero_legajo):
    """
    Busca el índice de un legajo en la lista
    Parámetro: int
    Retorna: int (índice o -1 si no está).
    """
    i = 0
    posicion = -1
    while i < len(datos.legajo) and posicion == -1:
        if datos.legajo[i] == numero_legajo:
            posicion = i
        i = i + 1
    return posicion

def leer_opcion_1_2(texto):
    """
    Pide una opción y valida que sea 1 o 2.
    Parámetro: string.
    Retorna: int (1 o 2).
    """
    v = None
    valido = False
    while not valido:
        v = leer_entero(texto)
        if v == 1 or v == 2:
            valido = True
        else:
            print("Opción inválida. Elegí 1 o 2.")
    return v
        
def cargar_un_alumno():
    """
    Carga  un alumno y agrega sus datos a las listas correspondientes
    """
    print('\n--- CARGAR UN ALUMNO ---')

    nom = None
    while nom is None:
        nom = leer_nombre('Apellido, Nombre: ')
        if nom is None:
            print('Nombre inválido (mín. 3 chars).')
    nom = normalizar_nombre(nom)

    gen = None
    while gen is None:
        g_in = input('Género (F/M/X): ')
        if len(g_in) == 0:
            gen = None
        else:
            gen = ascii_a_mayus(g_in[0])
        if not validar_genero(gen):
            print('Género inválido.')
            gen = None

    leg = None
    while leg is None:
        leg_in = leer_entero('Legajo (6 dígitos): ')
        if not validar_legajo(leg_in):
            print('Legajo inválido.')
        else:
            if buscar_legajo(leg_in) != -1:
                print('El legajo ya existe.')
            else:
                leg = leg_in

    est = None
    while est is None:
        e_in = leer_entero('Estado (1=activo, 0=inactivo): ')
        if not validar_estado(e_in):
            print('Estado inválido.')
        else:
            est = e_in

    materias = 5
    fila = []
    j = 0
    while j < materias:
        n = None
        while n is None:
            n = leer_entero('Nota materia ' + str(j + 1) + ' (1..10): ')
            if not validar_nota(n):
                print('Nota inválida.')
                n = None
        fila = fila + [n]
        j = j + 1

    datos.nombre += [nom]
    datos.genero += [gen]
    datos.legajo += [leg]
    datos.estado += [est]
    datos.calificaciones += [fila]

    print('---Alumno cargado.---')