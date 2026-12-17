from systemGH import grade_upper, grade_fall
from DataGrades import data_grade_change, clear_menu
from settings import settings_load, settings_change
from systemGH import grades_subj_change()

def menu():
    while True:
        print(f"{"-"*40}\n{" "*10}GradeHelper by exxeqa\n{"-"*40}")
        print("1. How many grades do I need to get to improve my grade\n"
              "2. How low can the grade fall\n"
              "3. Add new subjects, grades\n"
              "4. Change subject`s grades"
              "5. Subject clear menu\n"
              "6. Settings.\n"
              "7. Exit")
        choose = int(input("Choose mode: "))
        if choose == 1:
            needed_grades, avgG, avg_new, subject = grade_upper()
            print(f"To improve your {subject} | {avgG} grade to {avg_new} grade, you need get {needed_grades} marks")
            continue
        elif choose == 2:
            needed_grades, avgG, avg_new, subject = grade_fall()
            print(f"If you get {needed_grades} worst grades on {subject} your grade decrease from {avgG} to {avg_new}")
            continue
        elif choose == 3:
            data_grade_change()
            continue
        elif choose == 4:
            grades_subj_change()
            continue
        elif choose == 5:
            clear_menu()
            continue
        elif choose == 6:
            data = settings_load()
            print(data)
            settings_change()
        elif choose == 7:
            break
        else:
            print("Print between 1-7")
            continue

menu()