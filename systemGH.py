from DataGrades import data_grade_load
from settings import settings_load
grades = []
avgG = 0

def grades_check():
    global grades, avgG
    data = data_grade_load()
    G = settings_load()
    G = G["gradeG"]
    G = int(G)
    print(G)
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
    avgG = sum(grades) / len(grades)
    avgG = round(avgG, 2)
    avgN = float(input(f"Which desired grade (avg now: {avgG})? "))
    B = (avgN*len(grades)-sum(grades)) / (G - avgN)
    B = round(B)
    return B, avgG, avgN, subject