def sacar_espacios(palabra):
    """
    Quita espacios en blanco al inicio y al final
    Parámetros: string
    Retorna:
        string: texto sin espacios al inicio/fin.
    """
    inicio = 0
    fin = len(palabra) - 1

    while inicio <= fin and palabra[inicio] == " ":
        inicio = inicio + 1
        
    while fin >= inicio and palabra[fin] == " ":
        fin = fin - 1
        
    resultado = ""
    i = inicio
    while i <= fin:
        resultado = resultado + palabra[i]
        i = i + 1
        
    return resultado

def validar_nombre(palabra):
    """
    Valida que el nombre tenga al menos 3 caracteres.
    Parámetro:string
    Retorna: True si es válido, False si no.
    """
    s_texto = "" + palabra
    s_texto = sacar_espacios(s_texto)

    es_valido = False
    if len(s_texto) >= 3:
        es_valido = True
    return es_valido

def validar_genero(genero):
    """
    Valida género permitido
    Parámetros:string
    Retorna: bool
    """
    es_valido = False
    if genero in ("F", "M", "X"):
        es_valido = True
    return es_valido

def validar_legajo(numero):
    """
    Valida que el legajo sea un entero de 6 dígitos.
    Parámetro:int
    Retorna: bool
    """
    es_valido = False
    if numero is not None:
        if numero >= 100000 and numero <= 999999:
            es_valido = True
    return es_valido

def validar_estado(estado):
    """
    Valida estado (0 o 1).
    Parámetro: int Retorna: boolean
    """
    es_valido = False
    if estado == 0 or estado == 1:
        es_valido = True
    return es_valido

def validar_nota(nota):
    """
    Valida nota del 1 al 10. Parámetro:int Retorna: bool
    """
    es_valido = False
    if nota is not None:
        if nota >= 1 and nota <= 10:
            es_valido = True
    return es_valido
