from DataGrades import data_grade_load
from settings import settings_load
grades = []
avgG = 0

def grades_check():
    global grades, avgG
    data = data_grade_load()
    settings_data = settings_load()

    print(data)

    while True:
        try:
            subject = input("Which subject would you like to choose? ")
            grades = data[subject]
            break
        except KeyError:
            print("Subject does not exist!")
            continue

    grades = [i for i in grades if i != '']
    grades = list(map(int, grades))
    print(grades)

    G = settings_data["gradeG"]
    G = int(G)
    avgG = sum(grades) / len(grades)
    avgG = round(avgG, 2)

    if settings_data["AutoG"] == int(1):
        avgN = 4.5
    else:
        avgN = float(input(f"Which desired grade (avg now: {avgG})? "))

    B = (avgN*len(grades)-sum(grades)) / (G - avgN)
    B += 0.3
    B = round(B)
    if B == 0:
        B = 1
    else:
        pass

    return B, avgG, avgN, subject