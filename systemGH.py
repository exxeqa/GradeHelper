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

def grades_mult_load(grades):
    mult_grades = []
    plain_grades = []
    for grade in grades:
        if "*" in grade:
            mult_grades.append(grade)
        else:
            plain_grades.append(grade)
    return mult_grades, plain_grades

def str_check(value, weight):
    try:
        float(value)
    except ValueError:
        print(f"Error. grade {value} is text, not value")
        return 1
    try:
        float(weight)
    except ValueError:
        print(f"Error. multiplier {weight} is text, not value")
        return 1
    return 0


def multiplier_sing_check(grade):
    if "*" not in grade:
        print("Error. multiplier sign does not exist. Use *")
        return 1
    if grade.count("*") != 1:
        print("Error. too many * signs")
        return 1
    return 0


def grades_with_mult(grades):
    mult_grades_all, plain = grades_mult_load(grades)
    mult_grades = []
    mult_grades_weight = 0
    for grade in mult_grades_all:
        if multiplier_sing_check(grade) == 1:
            continue
        value, weight = grade.split("*")
        if str_check(value, weight) == 1:
            continue
        mult_grades.append(float(value) * float(weight))
        mult_grades_weight += float(weight)
    plain_ok = []
    for grade in plain:
        if str_check(grade, grade) == 1:
            continue
        plain_ok.append(float(grade))
    plain = plain_ok

    return plain, mult_grades, mult_grades_weight

def grades_load(subject, data):
    global grades, mult_grades, mult_grades_weight
    grades = data[subject]
    grades = [i for i in grades if i != '']
    print(subject, grades)
    mode = 0
    for grade in grades:
        if "*" in grade:
            mode += 1
        else:
            mode += 0
    if mode == 0:
        pass
    else:
        grades, mult_grades, mult_grades_weight = grades_with_mult(grades)
        return grades, mult_grades, mult_grades_weight
    grades = list(map(float, grades))
    return grades, [], 0

def avg_processing(sum_grades, weight):
    global avgG
    avgG = sum_grades / weight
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

def grades_clue(grades, mult_grades, mult_grades_weight):
    sum_grades = sum(grades) + sum(mult_grades)
    weight = len(grades) + mult_grades_weight
    return sum_grades, weight

def needed_grades_processing(needed_avg, sum_grades, weight, h_g):
    print(needed_avg, sum_grades, weight, h_g)
    needed_grades = (needed_avg * weight - sum_grades) / (h_g - needed_avg)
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

def avg_global(needed_grades, sum_grades, weight, h_g):
    avg = (sum_grades + needed_grades * h_g) / (weight + needed_grades)
    avg = round(avg, 2)
    return avg

def grade_upper():
    global grades, avgG

    data, settings_data = datas_load_processing()
    print(data)

    subject = subj_choose(data)
    grades, mult_grades, mult_grades_weight = grades_load(subject, data)

    print(grades)

    sum_grades, weight = grades_clue(grades, mult_grades, mult_grades_weight)

    h_g = helper_grade(settings_data)

    avgG = avg_processing(sum_grades, weight)

    needed_avg = needed_avg_func(settings_data, 1)

    needed_grades = needed_grades_processing(needed_avg, sum_grades, weight, h_g)

    avg_new = avg_global(needed_grades, sum_grades, weight, h_g)

    return needed_grades, avgG, avg_new, subject

def grade_fall():
    global grades, avgG

    data, settings_data = datas_load_processing()
    print(data)

    subject = subj_choose(data)
    grades, mult_grades, mult_grades_weight = grades_load(subject, data)

    print(grades)

    sum_grades, weight = grades_clue(grades, mult_grades, mult_grades_weight)

    min_grade = min_grade_fall()

    avgG = avg_processing(sum_grades, weight)

    needed_avg = needed_avg_func(settings_data, 2)

    needed_grades = needed_grades_processing(needed_avg, sum_grades, weight, min_grade)

    avg_new = avg_global(needed_grades, sum_grades, weight, min_grade)

    return needed_grades, avgG, avg_new, subject
