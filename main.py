from systemGH import grades_check
from DataGrades import data_grade_change, clear_menu

def menu():
    while True:
        print(f"{"-"*40}\n{" "*10}GradeHelper by exxeqa\n{"-"*40}")
        print("1. How many grades do I need to get to improve my grade\n2. Add new subjects, grades\n3. Subject clear menu\n4. Settings.\n5. Exit")
        choose = int(input("Choose mode: "))
        if choose == 1:
            needed_grades, avgG, avgN, subject = grades_check()
            print(f"To improve your {subject} | {avgG} grade to {avgN} grade, you need get {needed_grades} top marks")
            continue
        elif choose == 2:
            data_grade_change()
            continue
        elif choose == 3:
            clear_menu()
            continue
        elif choose == 4:
            break
        else:
            print("Print between 1-5")
            continue

menu()