from .validar import sacar_espacios, validar_nombre

def leer_entero(texto):
    """
    Lee un entero desde input. Parámetro: string -> mensaje a mostrar.
    Retorna: int o None si no es numérico.
    """
    valor = input(texto)
    es_numero = True
    k = 0
    while k < len(valor) and es_numero:
        ch = valor[k]
        if ch < "0" or ch > "9":
            es_numero = False
        k = k + 1

    resultado = None
    if es_numero and len(valor) > 0:
        resultado = int(valor)
    return resultado

def leer_nombre(texto):
    """
    Lee un nombre, recorta espacios y valida longitud mínima.
    Parámetro: string
    Retorna: nombre o None si no es válido.
    """
    valor_texto = input(texto)
    valor = sacar_espacios(valor_texto)

    resultado = None
    es_valido = validar_nombre(valor)
    if es_valido:
        resultado = valor
    return resultado

def ascii_a_mayus(ch):
    """
    Convierte una letra a mayúscula usando ASCII (solo A-Z/a-z).
    Parámetros: ch (str, len=1).
    Retorna: str (len=1).
    """
    codigo = ord(ch)
    resultado = ch
    if codigo >= 97 and codigo <= 122:  # 'a'..'z'
        resultado = chr(codigo - 32)    # a->A
    return resultado

def ascii_a_minus(ch):
    """
    Convierte una letra a minúscula usando ASCII (solo A-Z/a-z).
    Parámetros: ch (str, len=1).
    Retorna: str (len=1).
    """
    codigo = ord(ch)
    resultado = ch
    if codigo >= 65 and codigo <= 90:   # 'A'..'Z'
        resultado = chr(codigo + 32)    # A->a
    return resultado

def capitalizar_palabra(palabra):
    """
    Capitaliza una palabra sin usar upper/lower:
    primera letra a MAYÚSCULA, resto a minúscula (ASCII).
    Parámetros: palabra (str).
    Retorna: str.
    """
    resultado = palabra
    if len(palabra) > 0:
        primera = ascii_a_mayus(palabra[0])
        resto = ""
        i = 1
        while i < len(palabra):
            resto = resto + ascii_a_minus(palabra[i])
            i = i + 1
        resultado = primera + resto
    return resultado


def caracteres_por_espacios(texto):
    """
    Separa en tokens por secuencias de espacios (sin split()).
    Parámetros: texto (str).
    Retorna: list[str] (tokens no vacíos).
    """
    tokens = []
    actual = ""
    i = 0
    while i < len(texto):
        ch = texto[i]
        if ch == " ":
            if len(actual) > 0:
                tokens = tokens + [actual]
                actual = ""
        else:
            actual = actual + ch
        i = i + 1
    if len(actual) > 0:
        tokens = tokens + [actual]
    return tokens

def normalizar_bloque(texto):
    """
    Normaliza un bloque de texto: recorta, colapsa espacios y capitaliza tokens.
    Parámetros:
        texto (str).
    Retorna:
        str normalizado.
    """
    limpio = sacar_espacios(texto)
    partes = caracteres_por_espacios(limpio)

    j = 0
    resultado = ""
    if len(partes) > 0:
        resultado = capitalizar_palabra(partes[0])
        j = 1
        while j < len(partes):
            resultado = resultado + " " + capitalizar_palabra(partes[j])
            j = j + 1
    return resultado

def normalizar_nombre(texto):
    """
    Normaliza un nombre completo SIN split ni slicing:
    - Si hay coma: interpreta 'Apellido, Nombre' y normaliza cada bloque.
    - Si NO hay coma: normaliza el bloque completo.
    Parámetros:
        texto (str).
    Retorna:
        str normalizado.
    """
    coma = -1
    i = 0
    while i < len(texto) and coma == -1:
        if texto[i] == ",":
            coma = i
        i = i + 1

    resultado = ""
    if coma == -1:
        bloque = ""
        i = 0
        while i < len(texto):
            bloque = bloque + texto[i]
            i = i + 1
        resultado = normalizar_bloque(bloque)
    else:
        apellido = ""
        i = 0
        while i < coma:
            apellido = apellido + texto[i]
            i = i + 1

        nombre = ""
        i = coma + 1
        while i < len(texto):
            nombre = nombre + texto[i]
            i = i + 1

        apellido = normalizar_bloque(apellido)
        nombre = normalizar_bloque(nombre)
        resultado = apellido + ", " + nombre
    return resultado
