from systemGH import grades_check
from DataGrades import data_grade_change, clear_menu
from settings import settings_load, settings_change

def menu():
    while True:
        print(f"{"-"*40}\n{" "*10}GradeHelper by exxeqa\n{"-"*40}")
        print("1. How many grades do I need to get to improve my grade\n"
              "2. Add new subjects, grades\n"
              "3. Subject clear menu\n"
              "4. Settings.\n"
              "5. How low can the rating fall\n"
              "6. Exit")
        choose = int(input("Choose mode: "))
        if choose == 1:
            needed_grades, avgG, avgN, subject = grades_check()
            print(f"To improve your {subject} | {avgG} grade to {avgN} grade, you need get {needed_grades} marks")
            continue
        elif choose == 2:
            data_grade_change()
            continue
        elif choose == 3:
            clear_menu()
            continue
        elif choose == 4:
            data = settings_load()
            print(data)
            settings_change()
        elif choose == 6:
            pass
        elif choose == 5:
            break
        else:
            print("Print between 1-6")
            continue

menu()