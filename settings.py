import ast

def settings_save(changed_data):
    with open(r"C:\GradeHelper\data\settings.txt", "w") as file:
        file.write(changed_data)

def settings_load():
    with open(r"C:\GradeHelper\data\settings.txt", "r", encoding="utf-8") as file:
        data = file.read().strip()
    if not data:
        return {}
    return ast.literal_eval(data)


def settings_change():
    data = settings_load()
    choose = 0
    while True:
        try:
            choose = int(input("1. Grade that will be used in the new AVG\n"
                               "2. Automatically choose best 5 mark (4.5) as improve grade |0 - off | 1 - on|"))
            break
        except ValueError:
            print("Please enter a number!")
            continue
    if choose == 1:
        data["gradeG"] = input("Enter the grade that will be used in the new AVG\n")
    elif choose == 2:
        data["AutoG"] = int(input("|0 - off | 1 - on|\n"))
    else:
        print("Please enter a number between 1 and 2")
    settings_save(repr(data))