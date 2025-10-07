from .validar import validar_nota
from .entrada import leer_entero

def calcular_promedios(CAL):
    nueva_lista_promedios = []
    for i in range(len(CAL)):
        suma = 0
        for j in range(len(CAL[i])):
            nota = CAL[i][j]
            if not validar_nota(nota):
                return []
            suma += nota
        largo = len(CAL[i])
        prom = suma / largo if largo > 0 else 0
        nueva_lista_promedios = nueva_lista_promedios + [prom]
    return nueva_lista_promedios

def construir_indices(n):
    indice = []
    for i in range(n):
        indice = indice + [i]
    return indice

def particionar_por_promedios(index, promedios, bajo, alto, asc):
    p = promedios[index[(bajo + alto) // 2]]
    i = bajo
    j = alto
    while i <= j:
        if asc:
            while promedios[index[i]] < p: i += 1
            while promedios[index[j]] > p: j -= 1
        else:
            while promedios[index[i]] > p: i += 1
            while promedios[index[j]] < p: j -= 1
        if i <= j:
            t = index[i]; index[i] = index[j]; index[j] = t
            i += 1; j -= 1
    return i, j

def quicksort_indices_por_promedios(index, promedios, bajo, alto, asc):
    if bajo >= alto: return
    i, j = particionar_por_promedios(index, promedios, bajo, alto, asc)
    quicksort_indices_por_promedios(index, promedios, bajo, j, asc)
    quicksort_indices_por_promedios(index, promedios, i, alto, asc)


def ordenar_indices_por_promedio(promedios, asc):
    n = len(promedios)
    index = construir_indices(n)
    if n > 0:
        quicksort_indices_por_promedios(index, promedios, 0, n - 1, asc)
    return index

def leer_orden():
    print("Cómo querés ordenar los promedios?")
    print("1 = Ascendente | 2 = Descendente")
    v = leer_entero("Selección: ")
    if v == 1: return True
    if v == 2: return False
    print("Entrada inválida. Se usará descendente por defecto.")
    return False

def promedios_por_materia(CAL):
    filas = len(CAL)
    if filas == 0: return []
    cols = len(CAL[0])
    lista = []
    for c in range(cols):
        s = 0
        for f in range(filas):
            s += CAL[f][c]
        prom = s / filas if filas > 0 else 0
        lista = lista + [prom]
    return lista

def materias_mayor_promedio(CAL):
    proms = promedios_por_materia(CAL)
    if len(proms) == 0:
        return [], 0.0
    maxv = proms[0]
    for i in range(1, len(proms)):
        if proms[i] > maxv:
            maxv = proms[i]
    idxs = []
    for i in range(len(proms)):
        if abs(proms[i] - maxv) < 1e-9:
            idxs = idxs + [i]
    return idxs, maxv

def promedio_de_alumno(i, CAL):
    suma = 0
    for j in range(len(CAL[i])):
        n = CAL[i][j]
        if not validar_nota(n):
            return 0.0
        suma += n
    largo = len(CAL[i])
    return (suma / largo) if largo > 0 else 0.0

def contar_notas_por_materia(CAL, numero_materia):
    filas = len(CAL)
    if filas == 0: return []
    cols = 5
    if cols == 0: return []
    if numero_materia < 1 or numero_materia > cols: return []
    cidx = numero_materia - 1
    conteo = []
    for _ in range(10):
        conteo = conteo + [0]
    for f in range(filas):
        if cidx < len(CAL[f]):
            nota = CAL[f][cidx]
            if 1 <= nota <= 10:
                pos = nota - 1
                actual = conteo[pos]
                conteo[pos] = actual + 1
    return conteo