#_-Registro de Estudiantes---
#---Objetivos --> Practicar diccionarios anidados  y calculos

# 1.- Pedimos datos, 2.- Validamos 3.- Calculamos, 4.- Guardamos 5.- Imprimimos

student_dict = {}

def add_note():
    name = input("Add the Student's name: ").strip()
    print("Enter your marks")
    notes = []
    for i in range(3):
        try:
            note = float(input(f"Enter {i+1}: "))
            if note <= 0:
               print("Note cannot be negative")
            notes.append(note)

        except ValueError:
            print("Note: this must be a numeric value")
            return

    if name in student_dict:
        print("The name appears in the diccionary")
    else:
        student_dict[name] = notes
        print(f"Student {name} successfully added")

def update_note():
    notes = []
    student = input("Ingresa el nombre a actualizar estudiante: ")
    if student in student_dict:
        print(f"Student {student}")
        for i in range(3):
            try:
               new_note = float(input(f"Enter {i+1}: "))
               if new_note <= 0:
                   print("Note cannot be negative")
                   return
               notes.append(new_note)
            except ValueError:
                print("The note must be numeric")
                return
        student_dict[student] = notes
        print(f"Student {student} updated successfully")
    else:
        print("Student not found")
   

def find_average():
    averages = {}
    for name, notes in student_dict.items():
        avg = sum(notes)/len(notes)
        averages[name] = avg
    return averages



def show_average():
    input_name = input("Enter the student's name to display the average: ")
    averages = find_average()
    if input_name in averages:
        print(f"Student {input_name} have a average: {averages[input_name]:.2f}")
    else:
        print("Student not found")

def searh_student():
    input_name = input("Enter the student's name: ")
    for name, notes in student_dict.items():
      if name.lower() == input_name.lower():
        print(f"Student {name} have note: {notes}")
    else:
        print("Student not found")

def  find_best_student():
    if not student_dict: 
        print("No students registered")
        return
    averages = find_average()
    best_student = max(averages, key=averages.get)
    if best_student:
        print(f"Best student: {best_student} with average {averages[best_student]:.2f}")
    else:
        print("No students registered")
        return
    
def min_max_student():
    if not student_dict:
        print("No students registered")
    min = int(input("Enter the min notes: "))
    max = int(input("Enter the max notes: "))
    print(f"Student with a average beetwen {min} and {max}")
    found = False
    for name, notes in student_dict.items():
         avg = sum(notes)/len(notes)
         if min <= avg <=max:
             print(f"{name} ---> {avg:2f}")

    found = True
    if not found:
        print("The Students not found")

def registro():
    with open("estudiantes.txt", "w") as archivo:
        archivo.write("Registro Estudiantes\n")
        for name, notes in student_dict.items():
            avg = sum(notes)/len(notes)
            archivo.write(f"Nombre: {name}, Notas: {notes}, Promedoio: {avg:.2f}\n") 
        print("Notes registered successfully")

def read_registro():
    print("*"*40)
    try:
        with open("estudiantes.txt", "r") as archivo:
            for line in archivo:
                print(line.strip())
        print("*"*30)
        print("Archivo read successfully")
    except FileNotFoundError:
        print("Archivo not found")



def menu():
    while True:
        print("*"*30)
        print("--------Control de Notas--------")
        print("1.- Agregar Nota")
        print("2.- Actualizar Nota")
        print("3.- Mostrar promedio por estudiante")
        print("4.- Buscar estudiante")
        print("5.- Mostrar el mejor estudiante")
        print("6.- Mostrar por filtro entre min y max")
        print("7.- Realizar un registro de Notas")
        print("8.- Leer Registro de Notas")
        print("9.- Salir")
        try:
            opcion = int(input("Ingresa una opcion: "))
        except ValueError:
            print("Opcion invalida, ingresa un dato valido")
            continue

        if opcion == 1:
            add_note()
        elif opcion == 2:
            update_note()
        elif opcion == 3:
            show_average()
        elif opcion == 4:
            searh_student()
        elif opcion == 5:
            find_best_student()
        elif opcion == 6:
            min_max_student()
        elif opcion == 7:
            registro()
        elif opcion == 8:
            read_registro()
        elif opcion == 9:
            print("Saliendo del programa")
            break
        else:
            print("Opcion invalida")

if __name__ == "__main__":
   menu()


    