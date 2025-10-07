def sacar_espacios(palabra):
    inicio = 0
    fin = len(palabra) - 1
    while inicio <= fin and palabra[inicio] == " ":
        inicio += 1
    while fin >= inicio and palabra[fin] == " ":
        fin -= 1
    return palabra[inicio:fin+1]

def validar_nombre(palabra):
    s_texto = "" + palabra
    s_texto = sacar_espacios(s_texto)
    return len(s_texto) >= 3

def validar_genero(genero):
    return genero in ("F","M","X")

def validar_legajo(numero):
    return numero is not None and (numero > 10000 and numero < 999999)

def validar_estado(estado):
    return estado in (0,1)

def validar_nota(nota):
    return nota is not None and (1 <= nota <= 10)
