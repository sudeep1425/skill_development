import json
def tot(marks):
    return sum(marks)

def pere(total,no_of_subjects):
    return (total/(no_of_subjects*100))*100

def grad(per):
    if per >= 90:
        return 'A'
    elif per >= 80:
        return 'B'
    elif per >= 70:
        return 'C'
    elif per >= 60:
        return 'D'
    else :
        return 'F'

def statu(marks):
    for i in marks:
        if i < 35:
            return 'Fail'
            # break
    return 'Pass'


def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    no_of_subjects = int(input("Enter number of subjects: "))
    marks = []
    for i in range(no_of_subjects):
        mark = int(input(f"Enter subject {i + 1} mark: "))
        marks.append(mark)

    total  = tot(marks)
    per = pere(total,no_of_subjects)
    grade = grad(per)
    status = statu(marks)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "percentage": per,
        "grade": grade,
        "status": status
    }

    students = []

    try:
        with open("student.json", "r") as file:
            students = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        students = []

    students.append(student)

    with open("student.json", "w") as file:
        json.dump(students, file, indent=4)

def view_students():
    try:
        with open("student.json","r") as data:
            students = json.load(data)
            for std in students:
                print("Student Records:")
                print(f"Name: {std['name']}")
                print(f"Roll Number: {std['roll']}")
                print(f"Marks: {std['marks']}")
                print(f"Total: {std['total']}")
                print(f"Percentage: {std['percentage']}")
                print(f"Grade: {std['grade']}")
                print(f"Status: {std['status']}")
    except FileNotFoundError:
        print("No student records found.")



while True:
    print("Student record management system")
    print("1. Add student record")
    print("2. View student records")   
    print("3. Exit")
    choice =  input("Enter your choice: ")
    match choice:
        case "1":
            add_student()
        case "2":
            view_students()
        case "3":
            print("Exiting...")
            break
        case _:
            print("Invalid choice. Please try again.")
            