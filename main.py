from alumnos import carga_alumno, ordenar_promedios,materias_de_mayor_promedio, buscar_alumno_legajo, conteo_notas_materia, mostrar_alumnos_activos

def menu():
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
                carga_alumno()
                print()
            case "2":
                mostrar_alumnos_activos()
                print()
            case "3":
                ordenar_promedios()
                print()
            case "4":
                materias_de_mayor_promedio()
                print()
            case "5":
                buscar_alumno_legajo()
                print()
            case "6":
                conteo_notas_materia()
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