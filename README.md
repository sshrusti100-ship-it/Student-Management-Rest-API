#  Student Management REST API

##  Project Overview

Student Management REST API is a backend application developed using **Python and Flask**.

This project is used to manage student records through **RESTful API endpoints**.

The application supports **CRUD operations** (Create, Read, Update, Delete) and uses **JWT Authentication** to secure API access.

---

#  Features

✅ Add new student details

✅ View all student records

✅ View student details by ID

✅ Update student information

✅ Delete student records

✅ JWT-based authentication

✅ JSON file-based data storage

✅ API testing using Postman

---

# Technologies Used

- **Python**
- **Flask Framework**
- **REST API**
- **JWT Authentication**
- **Postman**
- **JSON File Handling**
- **Visual Studio Code**

---

#  Project Structure

---

#  File Description

## app.py

Main Flask application file.

It contains:

- Flask server configuration
- API routes
- JWT authentication setup


## student.py

Contains the **Student class** and student attributes.


## operations.py

Handles student data operations:

- Loading student records
- Saving student records
- Adding student details
- Updating student details
- Deleting student details


## students.json

Stores student information in JSON format.

---

#  How to Run the Project

### Step 1: Install Required Packages
### Step 2: Run Flask Application
### Step 3: Test APIs

Use **Postman** to test all API endpoints.

---

#  API Endpoints

## Authentication

### POST /login

- Accepts username and password
- Generates JWT access token


## Student APIs

### GET /students

Fetch all student records.


### GET /students/<student_id>

Fetch student details using student ID.


### POST /students

Add a new student record.


### PUT /students/<student_id>

Update existing student information.


### DELETE /students/<student_id>

Delete a student record.

---

#  JWT Authentication

JWT (JSON Web Token) is used to secure the API.

### Authentication Flow:

1. User sends login credentials.

2. Server verifies the credentials.

3. Server generates an access token.

4. User sends the token to access protected APIs.

---

#  Key Concepts Implemented

✅ RESTful API Architecture

✅ CRUD Operations

✅ JSON Data Handling

✅ JWT Authentication

✅ API Testing using Postman

---

#  Future Enhancements

The following improvements can be added in future:

- Advanced error handling
- Database integration
- User registration system
- Role-based authentication
- JWT token expiry and refresh tokens
- Frontend integration
- API documentation using Swagger
- Cloud deployment

---

#  Developed By

**Shrusti Mathpati**

**Python Development Internship Project**

---

#  License

This project is developed for **educational and internship purposes**.