from DataGrades import data_grade_load
grades = []
avgG = 0
def grades_check():
    global grades, avgG
    data = data_grade_load()
    print(data)
    subject = input("Which subject would you like to choose? ")
    grades = data[subject]
    grades = [i for i in grades if i != '']
    grades = list(map(int, grades))
    print(grades)
    avgG = sum(grades) / len(grades)
    avgN = float(input(f"Which desired grade (avg now: {avgG})? "))
    G = 5
    B = (avgN*len(grades)-sum(grades)) / (G - avgN)
    B = round(B)
    return B, avgG, avgN, subject