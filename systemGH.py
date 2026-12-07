from DataGrades import data_grade_load
from settings import settings_load

grades = []
avgG = 0

def datas_load_processing():
    data = data_grade_load()
    settings_data = settings_load()
    return data, settings_data

def subj_choose():
    while True:
        try:
            subject = input("Which subject would you like to choose? ")
            return  subject
        except KeyError:
            print("Subject does not exist!")
            continue

def grades_load(subject, data):
    global grades
    grades = data[subject]
    grades = [i for i in grades if i != '']
    grades = list(map(int, grades))
    return grades

def avg_processing(grades):
    avgG = sum(grades) / len(grades)
    avgG = round(avgG, 2)
    return avgG

def helper_grade(settings_data):
    h_g = settings_data["gradeG"]
    h_g = int(h_g)
    return h_g

def avg_new_func(settings_data, mode):
    if mode == 1:
        if settings_data["AutoG"] == int(1):
            avg_new = 4.5
        else:
            avg_new = float(input(f"Which desired grade (avg now: {avgG})? "))
        return avg_new
    elif mode == 2:
        avg_new = float(input(f"Which being worsened grade (avg now: {avgG})? "))
        return avg_new
    else:
        return 0

def needed_grades_processing(avg_new, grades, h_g):
    needed_grades = (avg_new * len(grades) - sum(grades)) / (h_g - avg_new)
    needed_grades += 0.3
    needed_grades = round(needed_grades)
    if needed_grades == 0:
        needed_grades = 1
    else:
        pass
    return needed_grades

def min_grade_fall():
    min_grade = int(input("Enter worst grade "))
    return  min_grade

def grade_upper():
    global grades, avgG

    data, settings_data = datas_load_processing()
    print(data)

    subject = subj_choose()
    grades = grades_load(subject, data)

    print(grades)

    h_g = helper_grade(settings_data)

    avgG = avg_processing(grades)

    avg_new = avg_new_func(settings_data, 1)

    needed_grades = needed_grades_processing(avg_new, grades, h_g)

    return needed_grades, avgG, avg_new, subject

def grade_fall():
    global grades, avgG

    data, settings_data = datas_load_processing()
    print(data)

    subject = subj_choose()
    grades = grades_load(subject, data)

    print(grades)

    min_grade = min_grade_fall()

    avgG = avg_processing(grades)

    avg_new = avg_new_func(settings_data, 2)

    needed_grades = needed_grades_processing(avg_new, grades, min_grade)

    return needed_grades, avgG, avg_new, subject
