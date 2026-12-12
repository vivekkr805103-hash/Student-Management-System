students = []

# 1. STUDENT ADD
def add_student():
    print("\n===== ADD STUDENT =====")

    sr_no = input("Enter Sr No: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    roll_no = input("Enter Roll No: ")
    course = input("Enter Course: ")
    class_room = input("Enter Class Room No: ")
    address = input("Enter Address: ")
    state = input("Enter State: ")
    college = input("Enter College Name: ")
    university = input("Enter University Name: ")
    apaar_id = input("Enter Apaar ID: ")

    hindi = int(input("Enter Hindi Marks: "))
    english = int(input("Enter English Marks: "))
    maths = int(input("Enter Maths Marks: "))
    science = int(input("Enter Science Marks: "))
    social_science = int(input("Enter Social Science Marks: "))

    total = hindi + english + maths + science + social_science
    percentage = (total / 500) * 100
    average = total / 5

    subjects = {
        "Hindi": hindi,
        "English": english,
        "Maths": maths,
        "Science": science,
        "Social Science": social_science
    }

    student = {
        "sr_no": sr_no,
        "name": name,
        "age": age,
        "roll_no": roll_no,
        "course": course,
        "class_room": class_room,
        "address": address,
        "state": state,
        "college": college,
        "university": university,
        "apaar_id": apaar_id,
        "subjects": subjects,
        "total": total,
        "percentage": percentage,
        "average": average
    }

    students.append(student)

    print("\nStudent Added Successfully!")


# 2. STUDENT VIEW
def view_student():
    print("\n===== VIEW STUDENTS =====")

    if len(students) == 0:
        print("No Student Found")
        return

    for student in students:
        print("\nName:", student["name"])
        print("Roll No:", student["roll_no"])
        print("Course:", student["course"])
        print("Total:", student["total"])
        print("Percentage:", student["percentage"], "%")


# 3. STUDENT UPDATE
def update_student():
    roll = input("Enter Roll No to Update: ")

    for student in students:
        if student["roll_no"] == roll:

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Course")
            print("4. Update Address")

            choice = input("Enter Choice: ")

            if choice == "1":
                student["name"] = input("Enter New Name: ")

            elif choice == "2":
                student["age"] = input("Enter New Age: ")

            elif choice == "3":
                student["course"] = input("Enter New Course: ")

            elif choice == "4":
                student["address"] = input("Enter New Address: ")

            else:
                print("Invalid Choice")
                return

            print("Student Updated Successfully!")
            return

    print("Student Not Found")


# 4. STUDENT REPLACE
def replace_student():
    roll = input("Enter Roll No to Replace: ")

    for i in range(len(students)):
        if students[i]["roll_no"] == roll:

            print("Enter New Student Details")

            name = input("Enter New Name: ")
            age = input("Enter Age: ")
            course = input("Enter Course: ")

            students[i]["name"] = name
            students[i]["age"] = age
            students[i]["course"] = course

            print("Student Replaced Successfully!")
            return

    print("Student Not Found")


# 5. STUDENT REMOVE
def remove_student():
    roll = input("Enter Roll No to Remove: ")

    for student in students:
        if student["roll_no"] == roll:
            students.remove(student)
            print("Student Removed Successfully!")
            return

    print("Student Not Found")


# 6. SHOW TOPPER
def show_topper():
    if len(students) == 0:
        print("No Student Found")
        return

    topper = max(students, key=lambda x: x["total"])

    print("\n===== CLASS TOPPER =====")
    print("Name:", topper["name"])
    print("Roll No:", topper["roll_no"])
    print("Total Marks:", topper["total"])
    print("Percentage:", topper["percentage"])


# 7. SHOW LOWEST MARKS STUDENT
def show_lowest():
    if len(students) == 0:
        print("No Student Found")
        return

    lowest = min(students, key=lambda x: x["total"])

    print("\n===== LOWEST MARKS =====")
    print("Name:", lowest["name"])
    print("Roll No:", lowest["roll_no"])
    print("Total Marks:", lowest["total"])
    print("Percentage:", lowest["percentage"])


# 8. SUBJECT WISE FAIL
def subject_fail():
    roll = input("Enter Roll No: ")

    for student in students:
        if student["roll_no"] == roll:

            print("\n===== SUBJECT RESULT =====")

            for subject, marks in student["subjects"].items():

                if marks < 33:
                    print(subject, " : FAIL")
                else:
                    print(subject, " : PASS")

            return

    print("Student Not Found")


# 9. STUDENT CGPA
def student_cgpa():
    roll = input("Enter Roll No: ")

    for student in students:
        if student["roll_no"] == roll:

            percentage = student["percentage"]

            cgpa = percentage / 9.5

            print("Student Name:", student["name"])
            print("Percentage:", percentage)
            print("CGPA:", round(cgpa, 2))

            return

    print("Student Not Found")


# 10. EXIT
def exit_program():
    print("Thank You!")
    print("Student Management System Closed")


# MAIN MENU
while True:

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")

    print("1. Add Student")
    print("2. View Student")
    print("3. Update Student")
    print("4. Replace Student")
    print("5. Remove Student")
    print("6. Show Topper")
    print("7. Show Lowest Marks Student")
    print("8. Subject Wise Fail")
    print("9. Student CGPA")
    print("10. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        replace_student()

    elif choice == "5":
        remove_student()

    elif choice == "6":
        show_topper()

    elif choice == "7":
        show_lowest()

    elif choice == "8":
        subject_fail()

    elif choice == "9":
        student_cgpa()

    elif choice == "10":
        exit_program()
        break

    else:
        print("Invalid Choice! Try Again.")
