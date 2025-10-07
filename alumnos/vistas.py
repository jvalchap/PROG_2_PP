def mostrar_un_alumno(i, NOM, GEN, LEG, CAL):
    print()
    print("Legajo:", LEG[i])
    print("Género:", GEN[i])
    print("Apellido, Nombre:", NOM[i])
    print("Notas:", end="")
    for j in range(len(CAL[i])):
        if j > 0:
            print(" ", end="")
        print(CAL[i][j], end="")
    print() 
    
def recorrer_todos_activos(NOM, GEN, LEG, EST, CAL):
    alguno = False
    for i in range(len(LEG)):
        if EST[i] == 1:
            mostrar_un_alumno(i, NOM, GEN, LEG, CAL)
            alguno = True
    if not alguno:
        print("No hay alumnos activos.")
    
def mostrar_por_indices(indices, EST, NOM, GEN, LEG, CAL):
    hay = False
    for k in range(len(indices)):
        i = indices[k]
        if EST[i] == 1:
            mostrar_un_alumno(i, NOM, GEN, LEG, CAL)
            hay = True
    if not hay:
        print('No hay alumnos activos para mostrar.')