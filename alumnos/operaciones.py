from .entrada import leer_entero, leer_nombre, normalizar_nombre_completo
from .validar import validar_genero, validar_legajo, validar_estado, validar_nota

def buscar_legajo(LEG, numero_legajo):
    for i in range(len(LEG)):
        if LEG[i] == numero_legajo:
            return i
    return -1

def leer_opcion_1_2(txt):
    while True:
        v = leer_entero(txt)
        if v == 1 or v == 2:
            return v
        print("Opción inválida. Elegí 1 o 2.")
        
def cargar_un_alumno(NOM, GEN, LEG, EST, CAL):
    """
    Recibe las listas actuales y devuelve NUEVAS listas con el alumno agregado.
    """
    print('\n--- CARGAR UN ALUMNO ---')

    nom = None
    while nom is None:
        nom = leer_nombre('Apellido, Nombre: ')
        if nom is None:
            print('Nombre inválido (mín. 3 chars).')
    nom = normalizar_nombre_completo(nom)

    genero = None
    while genero is None:
        genero_input = input('Género (F/M/X): ')
        if len(genero_input) == 0:
            genero = None
        else:
            genero = genero_input[0].upper()
        if not validar_genero(genero):
            print('Género inválido.')
            genero = None

    legajo = None
    while legajo is None:
        legajo_input = leer_entero('Legajo (6 dígitos): ')
        if not validar_legajo(legajo_input):
            print('Legajo inválido.')
        else:
            if buscar_legajo(LEG, legajo_input) != -1:
                print('El legajo ya existe.')
            else:
                legajo = legajo_input

    estado = None
    while estado is None:
        estado_input = leer_entero('Estado (1=activo, 0=inactivo): ')
        if not validar_estado(estado_input):
            print('Estado inválido.')
        else:
            estado = estado_input

    materias = 5
    fila = []
    for j in range(materias):
        n = None
        while n is None:
            n = leer_entero('Nota materia ' + str(j+1) + ' (1..10): ')
            if not validar_nota(n):
                print('Nota inválida.')
                n = None
        fila = fila + [n]

    NOM2 = NOM + [nom]
    GEN2 = GEN + [genero]
    LEG2 = LEG + [legajo]
    EST2 = EST + [estado]
    CAL2 = CAL + [fila]

    print('---Alumno cargado.---')
    return NOM2, GEN2, LEG2, EST2, CAL2
