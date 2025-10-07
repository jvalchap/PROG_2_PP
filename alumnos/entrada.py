from .validar import sacar_espacios, validar_nombre

def leer_entero(txt):
    valor = input(txt)
    es_num = True
    for k in range(len(valor)):
        ch = valor[k]
        if ch < "0" or ch > "9":
            es_num = False
            break
    if not es_num or len(valor) == 0:
        return None
    return int(valor)

def leer_nombre(texto):
    valor_texto = input(texto)
    valor = sacar_espacios(valor_texto)
    if not validar_nombre(valor):
        return None
    return valor

def capitalizar_palabra(palabra):
    if len(palabra) == 0: return palabra
    return palabra[0].upper() + palabra[1:].lower()

def normalizar_componente_nombre(texto):
    partes = texto.split(" ")
    nuevas = []
    for i in range(len(partes)):
        p = partes[i]
        if len(p) != 0:
            nuevas = nuevas + [capitalizar_palabra(p)]
    if len(nuevas) == 0: return ""
    res = nuevas[0]
    for i in range(1, len(nuevas)):
        res = res + " " + nuevas[i]
    return res

def normalizar_nombre_completo(dato):
    texto = '' + dato
    coma = -1
    for i in range(len(texto)):
        if texto[i] == ',':
            coma = i
            break
    if coma == -1:
        return normalizar_componente_nombre(sacar_espacios(texto))
    apellido = sacar_espacios(texto[:coma])
    nombre   = sacar_espacios(texto[coma+1:])
    return normalizar_componente_nombre(apellido) + ', ' + normalizar_componente_nombre(nombre)
