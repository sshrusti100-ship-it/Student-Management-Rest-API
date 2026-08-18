from flask import Flask, jsonify, request

from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required
)
import operations
from student import Student
app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "kinetrexa_secret_key"

jwt = JWTManager(app)

@app.route("/")
def home():
    return "Welcome to Student Management REST API!"


# ---------------- GET ALL STUDENTS ---------------- #

@app.route("/students", methods=["GET"])
@jwt_required()
def get_students():
    operations.load_students()

    student_list = []

    for s in operations.students:
        student_list.append({
            "student_id": s.student_id,
            "name": s.name,
            "age": s.age,
            "gender": s.gender,
            "branch": s.branch,
            "semester": s.semester,
            "email": s.email,
            "phone": s.phone,
            "marks": s.marks,
            "attendance": s.attendance,
            "behaviour": s.behaviour
        })

    return jsonify(student_list)


# ---------------- GET STUDENT BY ID ---------------- #

@app.route("/students/<student_id>", methods=["GET"])
@jwt_required()
def get_student(student_id):
    operations.load_students()

    for s in operations.students:
        if s.student_id == student_id:
            return jsonify({
                "student_id": s.student_id,
                "name": s.name,
                "age": s.age,
                "gender": s.gender,
                "branch": s.branch,
                "semester": s.semester,
                "email": s.email,
                "phone": s.phone,
                "marks": s.marks,
                "attendance": s.attendance,
                "behaviour": s.behaviour
            })

    return jsonify({"message": "Student not found"}), 404


# ---------------- ADD STUDENT ---------------- #

@app.route("/students", methods=["POST"])
@jwt_required()
def add_student():
    operations.load_students()

    data = request.get_json()

    student = Student(
        data["student_id"],
        data["name"],
        data["age"],
        data["gender"],
        data["branch"],
        data["semester"],
        data["email"],
        data["phone"],
        data["marks"],
        data["attendance"],
        data["behaviour"]
    )

    operations.students.append(student)
    operations.save_students()

    return jsonify({"message": "Student added successfully"}), 201

@app.route("/students/<student_id>", methods=["PUT"])
@jwt_required()
def update_student(student_id):
    operations.load_students()

    data = request.get_json()

    for s in operations.students:
        if s.student_id == student_id:
            s.name = data.get("name", s.name)
            s.age = data.get("age", s.age)
            s.gender = data.get("gender", s.gender)
            s.branch = data.get("branch", s.branch)
            s.semester = data.get("semester", s.semester)
            s.email = data.get("email", s.email)
            s.phone = data.get("phone", s.phone)
            s.marks = data.get("marks", s.marks)
            s.attendance = data.get("attendance", s.attendance)
            s.behaviour = data.get("behaviour", s.behaviour)

            operations.save_students()

            return jsonify({"message": "Student updated successfully"})

    return jsonify({"message": "Student not found"}), 404
@app.route("/students/<student_id>", methods=["DELETE"])
@jwt_required()
def delete_student(student_id):
    operations.load_students()

    for s in operations.students:
        if s.student_id == student_id:
            operations.students.remove(s)
            operations.save_students()

            return jsonify({"message": "Student deleted successfully"})

    return jsonify({"message": "Student not found"}), 404
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "admin123":
        access_token = create_access_token(identity=username)

        return jsonify({
            "access_token": access_token
        }), 200

    return jsonify({
        "message": "Invalid username or password"
    }), 401


if __name__ == "__main__":
    app.run(debug=True)
