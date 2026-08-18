Student Management REST API

Project Overview

Student Management REST API is a backend application developed using Python and Flask. The project is designed to manage student information through RESTful API endpoints.

This application allows users to perform CRUD operations such as adding, viewing, updating, and deleting student records. JWT authentication is implemented to secure API access and allow only authenticated users to access protected resources.

Features

- Add new student details
- View all student records
- View student details by student ID
- Update existing student information
- Delete student records
- JWT-based authentication for API security
- JSON file-based data storage
- API testing using Postman

Technologies Used

- Python
- Flask Framework
- REST API
- JWT Authentication
- Postman
- JSON File Handling
- Visual Studio Code

Project Structure

Student-Management-REST-API

│── app.py
│── student.py
│── operations.py
│── students.json
│── requirements.txt
│── README.md

File Description

app.py

Main Flask application file that contains:

- Flask server configuration
- API routes
- JWT authentication setup

student.py

Contains the Student class and student attributes used for managing student information.

operations.py

Handles student data operations such as:

- Loading student records
- Saving student records
- Adding, updating, and deleting student details

students.json

Stores student records in JSON format.

How to Run the Project

Step 1: Install Required Packages

pip install -r requirements.txt

Step 2: Run Flask Application

python app.py

Step 3: Test APIs

Use Postman to test API endpoints and verify responses.

API Endpoints

Authentication

POST /login

- Accepts username and password.
- Generates JWT access token for authenticated users.

Student APIs

GET /students

- Retrieves all student records.

GET /students/<student_id>

- Retrieves a specific student record using student ID.

POST /students

- Adds a new student record.

PUT /students/<student_id>

- Updates existing student details.

DELETE /students/<student_id>

- Deletes a student record.

JWT Authentication

JWT (JSON Web Token) authentication is used to secure the student APIs.

Authentication Flow:

1. User sends login credentials through the login API.
2. Server verifies the credentials.
3. Server generates an access token.
4. The user sends the token in the Authorization header to access protected APIs.

Key Concepts Implemented

- RESTful API architecture
- CRUD operations
- JSON-based data handling
- API security using JWT Authentication
- API testing using Postman

Future Work

The following enhancements can be added in future versions:

- Implement advanced error handling with proper status codes.
- Replace JSON storage with a database system.
- Add user registration and role-based authentication.
- Implement JWT token expiry and refresh token functionality.
- Develop a frontend interface for better user interaction.
- Add API documentation using Swagger.
- Deploy the application on a cloud platform.

Developed By

Shrusti Mathpati

Python Development Internship Project

License

This project is developed for educational and internship purposes.