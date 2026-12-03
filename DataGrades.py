import ast

def data_grade_load():
    with open(r"C:\GradeHelper\data\GradeInfo.txt", "r") as file:
        data = file.read()
    data = ast.literal_eval(data)
    return data

def data_grade_change():
    data = data_grade_load()
    amount = int(input("How many subjects you want add: "))
    for i in range(amount):
        key = input("Subject: ")
        grades = input("Grades (separate by space): ")
        grades = grades.split(" ")
        data[key] = grades
    with open(r"C:\GradeHelper\data\GradeInfo.txt", "w") as file:
        file.write(str(data))