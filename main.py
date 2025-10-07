from alumnos import (
    nombre, genero, legajo, estado, calificaciones,
    carga_alumno, mostrar_alumnos_activos, ordenar_promedios,
    materias_de_mayor_promedio, buscar_alumno_legajo, conteo_notas_materia
)

def menu():
    NOM = nombre
    GEN = genero
    LEG = legajo
    EST = estado
    CAL = calificaciones

    while True:
        print('------------MENU DE SELECCIÓN------------')
        print('1- Cargar un alumno')
        print('2- Mostrar los alumnos activos')
        print('3- Mostrar lista ordenada de alumnos por promedio')
        print('4- Materia con mayor promedio general')
        print('5- Mostrar alumno por legajo')
        print('6- Cuántas veces se repite cada calificación en una materia?')
        print('7- Salir del menú')

        opcion = input("Elija una de las opciones: ")
        print()

        match opcion:
            case "1":
                NOM, GEN, LEG, EST, CAL = carga_alumno(NOM, GEN, LEG, EST, CAL)
                print()
            case "2":
                mostrar_alumnos_activos(NOM, GEN, LEG, EST, CAL)
                print()
            case "3":
                ordenar_promedios(NOM, GEN, LEG, EST, CAL)
                print()
            case "4":
                materias_de_mayor_promedio(CAL, NOM, GEN, LEG, EST)
                print()
            case "5":
                buscar_alumno_legajo(NOM, GEN, LEG, EST, CAL)
                print()
            case "6":
                conteo_notas_materia(CAL, NOM, GEN, LEG, EST)
                print()
            case "7":
                print('------------FIN DEL PROGRAMA------------')
                print()
                break
            case _:
                print('Opción inválida!')
                print()
                
if __name__ == "__main__":
    menu()