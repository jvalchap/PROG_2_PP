from . import datos

def mostrar_un_alumno(i):
    """
    Muestra los datos completos de un alumno
    Parámetro: índice del alumno a mostrar
    """
    print()
    print("Legajo:", datos.legajo[i])
    print("Género:", datos.genero[i])
    print("Apellido, Nombre:", datos.nombre[i])
    print("Notas:", end="")
    for j in range(len(datos.calificaciones[i])):
        if j > 0:
            print(" ", end="")
        print(datos.calificaciones[i][j], end="")
    print() 
    
def recorrer_todos_activos():
    """
    Recorre toda la lista de alumnos y muestra solo los activos
    """    
    alguno = False
    i = 0
    while i < len(datos.legajo):
        if datos.estado[i] == 1:
            mostrar_un_alumno(i)
            alguno = True
        i = i + 1
    if not alguno:
        print("No hay alumnos activos.")
    