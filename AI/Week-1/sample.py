import json

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = []

    for i in range(3):
        mark = int(input(f"Enter subject {i + 1} mark: "))
        marks.append(mark)

    total = sum(marks)
    percentage = total / 3

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "percentage": percentage
    }

    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except json.JSONDecodeError:
        students = []

    students.append(student)

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print("Student record saved!")

add_student()