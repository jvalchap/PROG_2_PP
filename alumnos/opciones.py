from .vistas import recorrer_todos_activos, mostrar_un_alumno
from .operaciones import cargar_un_alumno, leer_opcion_1_2, buscar_legajo
from .estadisticas import (
    calcular_promedios, ordenar_indices_por_promedio, leer_orden,
    materias_mayor_promedio, contar_notas_por_materia
)
from .validar import validar_legajo
from .entrada import leer_entero

def hay_alumnos(NOM):
    return len(NOM) > 0

def carga_alumno(NOM, GEN, LEG, EST, CAL):
    N, G, L, E, C = NOM, GEN, LEG, EST, CAL
    while True:
        N, G, L, E, C = cargar_un_alumno(N, G, L, E, C)
        seguir = leer_opcion_1_2("Querés cargar otro alumno? (1=Sí, 2=No): ")
        if seguir == 2:
            return N, G, L, E, C

def mostrar_alumnos_activos(NOM, GEN, LEG, EST, CAL):
    if not hay_alumnos(NOM):
        print("Primero tenés que cargar al menos 1 alumno.")
        return NOM, GEN, LEG, EST, CAL
    recorrer_todos_activos(NOM, GEN, LEG, EST, CAL)
    return NOM, GEN, LEG, EST, CAL

def ordenar_promedios(NOM, GEN, LEG, EST, CAL):
    if not hay_alumnos(NOM):
        print("Primero tenés que cargar al menos 1 alumno.")
        return NOM, GEN, LEG, EST, CAL

    proms = calcular_promedios(CAL)
    asc = leer_orden()
    index = ordenar_indices_por_promedio(proms, asc)

    print('\n--- ORDENADO POR PROMEDIO ---')
    for i in index:
        if EST[i] == 1:
            mostrar_un_alumno(i, NOM, GEN, LEG, CAL)
            print(f"Promedio: {proms[i]}")
            print()
    return NOM, GEN, LEG, EST, CAL

def materias_de_mayor_promedio(CAL, NOM, GEN, LEG, EST):
    if not hay_alumnos(NOM):
        print("Primero tenés que cargar al menos 1 alumno.")
        return NOM, GEN, LEG, EST, CAL

    index, materia_mayor = materias_mayor_promedio(CAL)
    print("Materia con mayor promedio general:")
    for i in index:
        print("MATERIA_" + str(i + 1))
    print("Promedio general máximo: " + str(materia_mayor))
    return NOM, GEN, LEG, EST, CAL

def buscar_alumno_legajo(NOM, GEN, LEG, EST, CAL):
    if not hay_alumnos(NOM):
        print("Primero tenés que cargar al menos 1 alumno.")
        return NOM, GEN, LEG, EST, CAL

    numero_legajo = leer_entero('Ingrese el legajo (6 dígitos): ')
    if not validar_legajo(numero_legajo):
        print('Legajo inválido!')
        return NOM, GEN, LEG, EST, CAL

    busqueda = buscar_legajo(LEG, numero_legajo)
    if busqueda == -1:
        print('No se encontró un alumno con ese legajo.')
        return NOM, GEN, LEG, EST, CAL

    if EST[busqueda] != 1:
        print('El alumno existe pero NO está activo.')
        return NOM, GEN, LEG, EST, CAL

    mostrar_un_alumno(busqueda, NOM, GEN, LEG, CAL)
    print(f"Estado: {EST[busqueda]}")

    prom = 0.0
    if len(CAL[busqueda]) > 0:
        prom = sum(CAL[busqueda]) / len(CAL[busqueda])

    print(f"Promedio: {prom}")
    print()
    return NOM, GEN, LEG, EST, CAL

def conteo_notas_materia(CAL, NOM, GEN, LEG, EST):
    if not hay_alumnos(NOM):
        print("Primero tenés que cargar al menos 1 alumno.")
        return NOM, GEN, LEG, EST, CAL

    columnas = 5
    numero_materia = leer_entero("Ingrese número de materia: ")
    if numero_materia is None or numero_materia < 1 or numero_materia > columnas:
        print("Número de materia inválido.")
        return NOM, GEN, LEG, EST, CAL

    conteo = contar_notas_por_materia(CAL, numero_materia)
    print("\nRepetición de notas para MATERIA_" + str(numero_materia) + ":")
    for nota in range(1, 11):
        print("Para la nota " + str(nota) + ": " + str(conteo[nota - 1]))
    print()
    return NOM, GEN, LEG, EST, CAL