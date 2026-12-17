import ast

def data_grade_load():
    try:
        with open(r"C:\GradeHelper\data\GradeInfo.txt", "r") as file:
            data = file.read()
    except:
        with open(r"C:\GradeHelper\data\GradeInfo.txt", "w") as file:
            file.write("{}")
            data = "{}"
    data = ast.literal_eval(data)
    return data

def data_grade_change():
    data = data_grade_load()
    while True:
        try:
            amount = int(input("How many subjects you want add: "))
            break
        except ValueError:
            print("Please enter a number!")
            continue
    for i in range(amount):
        key = input("Subject: ")
        grades = input("Grades (separate by space): ")
        grades = grades.split(" ")
        data[key] = grades
    with open(r"C:\GradeHelper\data\GradeInfo.txt", "w") as file:
        file.write(str(data))

def grades_subj_change():
    data = data_grade_load()
    while True:
        try:
            subject = input("Subject, grade which you want to change: ")
            data[subject] = input("Grade (separate by space): ")
            break
        except ValueError:
            print("Please enter a number!")
            continue
    for i in range(amount):
        key = input("Subject: ")
        grades = input("Grades (separate by space): ")
        grades = grades.split(" ")
        data[key] = grades
    with open(r"C:\GradeHelper\data\GradeInfo.txt", "w") as file:
        file.write(str(data))


def clear_menu():
    while True:
        print("1. Delete subject\n2. Clear all subjects (all file)")
        try:
            choice = int(input("Enter your choice: "))
            pass
        except ValueError:
            print("Please enter a number!")
            continue
        data = data_grade_load()
        if choice == 1:
            while True:
                subject = input("Enter subject which you want to delete: ")
                try:
                    del data[subject]
                    with open(r"C:\GradeHelper\data\GradeInfo.txt", "w") as file:
                        file.write(repr(data))
                    break
                except KeyError:
                    print("Subject does not exist!")
                    continue
            break
        elif choice == 2:
            with open(r"C:\GradeHelper\data\GradeInfo.txt", "w") as file:
                file.write("{}")
            break