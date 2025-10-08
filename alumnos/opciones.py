from .vistas import recorrer_todos_activos, mostrar_un_alumno
from .operaciones import cargar_un_alumno, leer_opcion_1_2, buscar_legajo
from .estadisticas import calcular_promedios, ordenar_indices_por_promedio, leer_orden, materias_mayor_promedio, contar_notas_por_materia
from .validar import validar_legajo
from .entrada import leer_entero
from .datos import nombre, estado, calificaciones

def requerir_al_menos_un_alumno():
    """
    Verifica que exista al menos un alumno cargado.
    Retorna: boolean
    """
    
    if len(nombre) > 0:
        return True
    print("Primero tenés que cargar al menos 1 alumno.")
    return False

def carga_alumno():
    """
    Consulta para seguir cargando alumnos
    """
    
    while True:
        cargar_un_alumno()
        seguir = leer_opcion_1_2("Querés cargar otro alumno? (1=Sí, 2=No): ")
        if seguir == 2:
            return

def mostrar_alumnos_activos():
    if not requerir_al_menos_un_alumno():
        return
    recorrer_todos_activos()
    
def ordenar_promedios():
    """
    Calcula promedios por alumno, pregunta orden (ASC/DESC),
    ordena por promedio y muestra cada alumno activo con su promedio.
    """
    
    if not requerir_al_menos_un_alumno():
        return
    proms = calcular_promedios()
    asc = leer_orden()
    idx = ordenar_indices_por_promedio(proms, asc)
    print('\n--- ORDENADO POR PROMEDIO ---')
    i = 0
    while i < len(idx):
        k = idx[i]
        if estado[k] == 1:
            mostrar_un_alumno(k)
            print(f"Promedio: {proms[k]}")
            print()
        i = i + 1

def materias_de_mayor_promedio():
    """
    Muestra la materia con mayor promedio general.

    """
    if not requerir_al_menos_un_alumno():
        return

    index, max_valor = materias_mayor_promedio(calificaciones)

    print("Materia(s) con mayor promedio general:")
    i = 0
    while i < len(index):
        print("MATERIA_" + str(index[i] + 1))
        i = i + 1

    print("Promedio general máximo: " + str(max_valor))

def buscar_alumno_legajo():
    """
    Pide un legajo y muestra los datos del alumno (si existe y está activo) incluyendo su promedio 
    """
    if not requerir_al_menos_un_alumno():
        return
    nro = leer_entero('Ingrese el legajo (6 dígitos): ')
    if not validar_legajo(nro):
        print('Legajo inválido!')
        return
    pos = buscar_legajo(nro)
    if pos == -1:
        print('No se encontró un alumno con ese legajo.')
        return
    if estado[pos] != 1:
        print('El alumno existe pero NO está activo.')
        return
    mostrar_un_alumno(pos)
    print(f"Estado: {estado[pos]}")
    prom = 0.0
    if len(calificaciones[pos]) > 0:
        prom = sum(calificaciones[pos]) / len(calificaciones[pos])
    print(f"Promedio: {prom}")
    print()

def conteo_notas_materia():
    """
    Pide una el numero de una materia y muestra cuántas veces se repite cada nota
    """
    
    if not requerir_al_menos_un_alumno():
        return
    columnas = 5
    
    num = leer_entero("Ingrese número de materia: ")
    if num is None or num < 1 or num > columnas:
        print("Número de materia inválido.")
        return
    conteo = contar_notas_por_materia(calificaciones, num)
    
    print("\nRepetición de notas para MATERIA_" + str(num) + ":")
    nota = 1
    while nota <= 10:
        print("Para la nota " + str(nota) + ": " + str(conteo[nota - 1]))
        nota = nota + 1
    print()
