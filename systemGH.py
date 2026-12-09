from DataGrades import data_grade_load
from settings import settings_load

grades = []
avgG = 0

def datas_load_processing():
    data = data_grade_load()
    settings_data = settings_load()
    return data, settings_data

def subj_choose(data):
    while True:
        subject = input("Which subject would you like to choose? ")
        try:
            data[subject]
        except KeyError:
            print("Subject does not exist!")
            continue
        return subject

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

def needed_avg_func(settings_data, mode):
    while True:
        if mode == 1:
            if settings_data["AutoG"] == int(1):
                needed_avg = 4.5
            else:
                try:
                    needed_avg = float(input(f"Which desired grade (avg now: {avgG})? "))
                except ValueError:
                    print("Please enter a number")
                    continue
            return needed_avg
        elif mode == 2:
            try:
                needed_avg = float(input(f"Which being worsened grade (avg now: {avgG})? "))
            except ValueError:
                print("Please enter a number")
                continue
            return needed_avg
        else:
            return 0


def needed_grades_processing(needed_avg, grades, h_g):
    needed_grades = (needed_avg * len(grades) - sum(grades)) / (h_g - needed_avg)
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

def avg_global(needed_grades, grades, h_g):
    avg = (sum(grades) + needed_grades * h_g) / (len(grades) + needed_grades)
    return avg

def grade_upper():
    global grades, avgG

    data, settings_data = datas_load_processing()
    print(data)

    subject = subj_choose(data)
    grades = grades_load(subject, data)

    print(grades)

    h_g = helper_grade(settings_data)

    avgG = avg_processing(grades)

    needed_avg = needed_avg_func(settings_data, 1)

    needed_grades = needed_grades_processing(needed_avg, grades, h_g)

    avg_new = avg_global(needed_grades, grades, h_g)

    return needed_grades, avgG, avg_new, subject

def grade_fall():
    global grades, avgG

    data, settings_data = datas_load_processing()
    print(data)

    subject = subj_choose(data)
    grades = grades_load(subject, data)

    print(grades)

    min_grade = min_grade_fall()

    avgG = avg_processing(grades)

    needed_avg = needed_avg_func(settings_data, 2)

    needed_grades = needed_grades_processing(needed_avg, grades, min_grade)

    avg_new = avg_global(needed_grades, grades, min_grade)

    return needed_grades, avgG, avg_new, subject
