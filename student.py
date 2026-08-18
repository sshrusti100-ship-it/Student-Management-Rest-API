class Student:

    def __init__(
        self,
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
    ):

        # Student Details
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.branch = branch
        self.semester = semester
        self.email = email
        self.phone = phone

        # Academic Details
        self.marks = marks
        self.attendance = attendance

        # Behaviour Details
        self.behaviour = behaviour

        # Automatic Grade
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"