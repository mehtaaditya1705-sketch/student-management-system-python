def load_students():
    students = {}

    with open("students.txt", 'r') as f:
        for line in f:
            name, marks = line.strip().split(",")
            students[name] = int(marks)

    return students


def save_students(students):
    with open("students.txt", "w") as f:
        for name, marks in students.items():
            f.write(name + "," + str(marks) + "\n")


def add_student(students, name, marks):
    students[name] = int(marks)


def delete_student(students, name):
    if name in students:
        del students[name]
        print("Deleted successfully.")
    else:
        print("Student not found.")


def topper_student(students):
    names = list(students.keys())
    first = names[0]

    max_marks = students[first]
    topper_name = first

    for name, marks in students.items():
        if marks > max_marks:
            max_marks = marks
            topper_name = name

    return topper_name, max_marks


def calculate_average(students):
    total = 0

    for marks in students.values():
        total += marks

    return total / len(students)


# -------- MAIN --------

students = load_students()

while True:
    print("\n--- Student Manager ---")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Show Topper")
    print("4. Show Average")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        marks = input("Enter marks: ")
        add_student(students, name, marks)
        save_students(students)

    elif choice == "2":
        print("Students:", students)

    elif choice == "3":
        name, marks = topper_student(students)
        print("Topper:", name, marks)

    elif choice == "4":
        avg = calculate_average(students)
        print("Average:", avg)

    elif choice == "5":
        name = input("Enter name to delete: ")
        delete_student(students, name)
        save_students(students)

    elif choice == "6":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice. Try again.")
