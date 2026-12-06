import ast

def settings_save(changed_data):
    with open(r"C:\GradeHelper\data\settings.txt", "w") as file:
        file.write(changed_data)

def settings_load():
    try:
        with open(r"C:\GradeHelper\data\settings.txt", "r") as file:
            data = file.read()
    except:
        with open(r"C:\GradeHelper\data\settings.txt", "w") as file:
            file.write("{}")
    data = ast.literal_eval(data)
    print(data)
    return data

def settings_change():
    data = settings_load()
    choose = 0
    G = 0
    while True:
        try:
            choose = int(input("1. Grade that will be used in the new AVG\n"))
            break
        except ValueError:
            print("Please enter a number!")
            continue
    if choose == 1:
        G = input("Enter the grade that will be used in the new AVG\n")
    else:
        pass
    data["gradeG"] = G
    settings_save(data)