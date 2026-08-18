from student import Student
import json
import os

students = []

# ---------------- LOAD STUDENTS ---------------- #

def load_students():
    global students
    students = []

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            try:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["student_id"],
                        item["name"],
                        item["age"],
                        item["gender"],
                        item["branch"],
                        item["semester"],
                        item["email"],
                        item["phone"],
                        item["marks"],
                        item["attendance"],
                        item["behaviour"]
                    )

                    students.append(student)

            except:
                students = []


# ---------------- SAVE STUDENTS ---------------- #

def save_students():

    data = []

    for student in students:

        data.append({
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "gender": student.gender,
            "branch": student.branch,
            "semester": student.semester,
            "email": student.email,
            "phone": student.phone,
            "marks": student.marks,
            "attendance": student.attendance,
            "behaviour": student.behaviour
        })

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)


# ---------------- ADD STUDENT ---------------- #

def add_student():

    try:

        print("\n========== ADD STUDENT ==========")

        student_id = input("Student ID : ")
        name = input("Name : ")
        age = int(input("Age : "))
        gender = input("Gender : ")
        branch = input("Branch : ")
        semester = input("Semester : ")
        email = input("Email : ")
        phone = input("Phone : ")
        marks = float(input("Marks : "))
        attendance = float(input("Attendance (%) : "))
        behaviour = input("Behaviour : ")

        student = Student(
            student_id,
            name,
            age,
            gender,
            branch,
            semester,
            email,
            phone,
            marks,
            attendance,
            behaviour
        )

        students.append(student)

        save_students()

        print("\nStudent Added Successfully!")
        print(f" Grade : {student.grade}")

        if attendance < 75:
            print(" Attendance Warning!")

        if behaviour.lower() == "excellent":
            print(" Excellent Behaviour Badge Awarded!")

        if marks >= 90:
            print(" Scholarship Eligible!")

    except ValueError:
        print("Invalid Input!")

# ---------------- VIEW STUDENTS ---------------- #

def view_students():

    if len(students) == 0:
        print("\n No Student Records Found!")
        return

    print("\n" + "=" * 60)
    print("ALL STUDENTS")
    print("=" * 60)

    for student in students:

        print(f"""
Student ID   : {student.student_id}
Name         : {student.name}
Age          : {student.age}
Gender       : {student.gender}
Branch       : {student.branch}
Semester     : {student.semester}
Email        : {student.email}
Phone        : {student.phone}
Marks        : {student.marks}
Grade        : {student.grade}
Attendance   : {student.attendance}%
Behaviour    : {student.behaviour}
""")
        print("-" * 60)


# ---------------- SEARCH STUDENT ---------------- #

def search_student():

    if len(students) == 0:
        print("\n No Student Records Found!")
        return

    search_id = input("\nEnter Student ID to Search: ")

    for student in students:

        if student.student_id == search_id:

            print("\n Student Found!\n")

            print(f"""
Student ID   : {student.student_id}
Name         : {student.name}
Age          : {student.age}
Gender       : {student.gender}
Branch       : {student.branch}
Semester     : {student.semester}
Email        : {student.email}
Phone        : {student.phone}
Marks        : {student.marks}
Grade        : {student.grade}
Attendance   : {student.attendance}%
Behaviour    : {student.behaviour}
""")
            return

    print("\n Student Not Found!")

# ---------------- UPDATE STUDENT ---------------- #

def update_student():

    if len(students) == 0:
        print("\n No Student Records Found!")
        return

    search_id = input("\nEnter Student ID to Update: ")

    for student in students:

        if student.student_id == search_id:

            print("\nLeave blank if you don't want to change a value.\n")

            name = input(f"Name ({student.name}): ")
            if name:
                student.name = name

            email = input(f"Email ({student.email}): ")
            if email:
                student.email = email

            phone = input(f"Phone ({student.phone}): ")
            if phone:
                student.phone = phone

            behaviour = input(f"Behaviour ({student.behaviour}): ")
            if behaviour:
                student.behaviour = behaviour

            marks = input(f"Marks ({student.marks}): ")
            if marks:
                student.marks = float(marks)
                student.grade = student.calculate_grade()

            attendance = input(f"Attendance ({student.attendance}%): ")
            if attendance:
                student.attendance = float(attendance)

            save_students()

            print("\n Student Updated Successfully!")
            return

    print("\n Student Not Found!")


# ---------------- DELETE STUDENT ---------------- #

def delete_student():

    if len(students) == 0:
        print("\n No Student Records Found!")
        return

    search_id = input("\nEnter Student ID to Delete: ")

    for student in students:

        if student.student_id == search_id:

            students.remove(student)

            save_students()

            print("\n Student Deleted Successfully!")
            return

    print("\n Student Not Found!")


# ---------------- DASHBOARD ---------------- #

def dashboard():

    print("\n" + "=" * 50)
    print("EDUTRACK PRO DASHBOARD")
    print("=" * 50)

    total_students = len(students)

    print(f" Total Students : {total_students}")

    if total_students == 0:
        print("\nNo student records available.")
        return

    topper = max(students, key=lambda x: x.marks)

    average_marks = sum(student.marks for student in students) / total_students

    print(f"\n Topper : {topper.name}")
    print(f" Marks : {topper.marks}")
    print(f"Average Marks : {average_marks:.2f}")

    print("\n Students with Attendance below 75%")

    found = False

    for student in students:
        if student.attendance < 75:
            print(f"- {student.name} ({student.attendance}%)")
            found = True

    if not found:
        print("None ")

    print("\n Excellent Behaviour Students")

    found = False

    for student in students:
        if student.behaviour.lower() == "excellent":
            print(f"- {student.name}")
            found = True

    if not found:
        print("None")

    print("\n Scholarship Eligible Students")

    found = False

    for student in students:
        if student.marks >= 90:
            print(f"- {student.name}")
            found = True

    if not found:
        print("None")

    print("=" * 50)