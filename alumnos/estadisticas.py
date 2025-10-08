from .validar import validar_nota
from .entrada import leer_entero
from .datos import calificaciones, estado, legajo

def redondear(x, decimales):
    """
    Redondeo manual
    Parámetros: x (float), decimales (int).
    Retorna: float redondeado.
    """
    factor = 1
    i = 0
    while i < decimales:
        factor = factor * 10
        i = i + 1

    y = x * factor
    if y >= 0:
        y = int(y + 0.5)
    else:
        y = int(y - 0.5)
    return y / factor

def iguales_redondeando(a, b, decimales):
    """
    Compara dos floats redondeando ambos a 'decimales'.
    Parámetros: a (float), b (float), decimales (int)
    Retorna: booleano
    """
    ra = redondear(a, decimales)
    rb = redondear(b, decimales)
    iguales = False
    if ra == rb:
        iguales = True
    return iguales


def calcular_promedios():
    """
    Retorna: lista con promedios o [] si hay nota inválida.
    """
    proms = []
    i = 0
    while i < len(calificaciones):
        suma = 0
        j = 0
        while j < len(calificaciones[i]):
            nota = calificaciones[i][j]
            if not validar_nota(nota):
                return []
            suma = suma + nota
            j = j + 1
        largo = len(calificaciones[i])
        if largo > 0:
            prom = suma / largo
        else:
            prom = 0
        proms = proms + [prom]
        i = i + 1
    return proms

def construir_indices(n):
    """
    Parámetro: int.
    Retorna: list[int].
    """
    indice = []
    i = 0
    while i < n:
        indice = indice + [i]
        i = i + 1
    return indice

def particionar_por_promedios(index, promedios, bajo, alto, asc):
    """
    Partición de quicksort sobre índices según promedios.
    Parámetros: index (list[int]), promedios (list[float]), bajo (int),
                alto (int), asc (bool).
    Retorna: tuple(int, int) -> (i, j).
    """
    p = promedios[index[(bajo + alto) // 2]]
    i = bajo
    j = alto
    while i <= j:
        if asc:
            while promedios[index[i]] < p:
                i = i + 1
            while promedios[index[j]] > p:
                j = j - 1
        else:
            while promedios[index[i]] > p:
                i = i + 1
            while promedios[index[j]] < p:
                j = j - 1
        if i <= j:
            t = index[i]
            index[i] = index[j]
            index[j] = t
            i = i + 1
            j = j - 1
    return i, j

def quicksort_indices_por_promedios(index, promedios, bajo, alto, asc):
    """
    Quicksort in-place sobre 'index' usando 'promedios' como clave.
    Parámetros: index (list[int]), promedios (list[float]),
                bajo (int), alto (int), asc (bool).
    Retorna: None.
    """
    if bajo < alto:
        i, j = particionar_por_promedios(index, promedios, bajo, alto, asc)
        quicksort_indices_por_promedios(index, promedios, bajo, j, asc)
        quicksort_indices_por_promedios(index, promedios, i, alto, asc)

def ordenar_indices_por_promedio(promedios, asc):
    """
    Ordena y devuelve índices según promedios.
    Parámetros: promedios (list[float]), asc (bool).
    Retorna: list[int].
    """
    n = len(promedios)
    index = construir_indices(n)
    if n > 0:
        quicksort_indices_por_promedios(index, promedios, 0, n - 1, asc)
    return index

def leer_orden():
    """
    Pide orden (1 asc, 2 desc).
    Parámetros: ninguno.
    Retorna: bool (True=ascendente, False=descendente).
    """
    print("Cómo querés ordenar los promedios?")
    print("1 = Ascendente | 2 = Descendente")
    v = leer_entero("Selección: ")

    asc = False
    if v == 1:
        asc = True
    elif v == 2:
        asc = False
    else:
        print("Entrada inválida. Se usará descendente por defecto.")
        asc = False
    return asc

def promedios_por_materia(CAL):
    """
    Calcula promedio por materia (columna).
    Parámetros: CAL (list[list[int]]).
    Retorna: list[float].
    """
    lista = []
    filas = len(CAL)
    if filas > 0:
        cols = len(CAL[0])
        c = 0
        while c < cols:
            s = 0
            f = 0
            while f < filas:
                s = s + CAL[f][c]
                f = f + 1
            if filas > 0:
                prom = s / filas
            else:
                prom = 0
            lista = lista + [prom]
            c = c + 1
    return lista

def materias_mayor_promedio(CAL):
    """
    Devuelve (indices_maximos, valor_maximo) de promedios por materia.
    Comparación por igualdad usando redondeo manual (3 decimales).
    Parámetros: CAL (list[list[int]]).
    Retorna: (list[int], float).
    """
    indices = []
    max_valor = 0.0

    proms = promedios_por_materia(CAL)
    hay_promedios = False
    if len(proms) > 0:
        hay_promedios = True

    if hay_promedios:
        max_valor = proms[0]

        i = 1
        while i < len(proms):
            if proms[i] > max_valor:
                max_valor = proms[i]
            i = i + 1

        k = 0
        while k < len(proms):
            son_iguales = iguales_redondeando(proms[k], max_valor, 3)
            if son_iguales:
                indices = indices + [k]
            k = k + 1

    return indices, max_valor

def promedio_de_alumno(i, CAL):
    """
    Promedio de un alumno dado su índice.
    Parámetros: i (int), CAL (list[list[int]]).
    Retorna: float.
    """
    suma = 0
    valido = True

    j = 0
    while j < len(CAL[i]) and valido:
        n = CAL[i][j]
        if not validar_nota(n):
            valido = False
        else:
            suma = suma + n
        j = j + 1

    promedio = 0.0
    if valido:
        largo = len(CAL[i])
        if largo > 0:
            promedio = suma / largo
        else:
            promedio = 0.0
    else:
        promedio = 0.0
    return promedio

def contar_notas_por_materia(calificaciones, numero_materia):
    """
    Cuenta las notas del 1 al 10 en una materia.
    Parámetros: CAL (list[list[int]]), numero_materia (int).
    Retorna: lista de tamaño con la repetición de notas.
    """
    filas = len(calificaciones)
    columnas = 5

    conteo = []
    if filas > 0 and columnas > 0 and numero_materia >= 1 and numero_materia <= columnas:
        cidx = numero_materia - 1
        k = 0
        while k < 10:
            conteo = conteo + [0]
            k = k + 1

        f = 0
        while f < filas:
            if cidx < len(calificaciones[f]):
                nota = calificaciones[f][cidx]
                if nota >= 1 and nota <= 10:
                    pos = nota - 1
                    actual = conteo[pos]
                    conteo[pos] = actual + 1
            f = f + 1
    return conteo