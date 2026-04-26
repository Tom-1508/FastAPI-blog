# Step 1: Basic FastAPI setup

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "student result api is running"}

# Step 2: Fake database

students : list[dict] = [
    {"id": 1, "name": "Tamal", "marks": 89, "subject": "Python"},
    {"id": 2, "name": "Rahul", "marks": 76, "subject": "Java"},
    {"id": 3, "name": "Priya", "marks": 95, "subject": "DSA"},
    {"id": 4, "name": "Amit", "marks": 67, "subject": "Python"}
]

# Route 1 → Get all students

@app.get("/students")
def get_students():
    return students

# Route 2 → Get student by ID (Path Parameter)

@app.get("/students/{student_id}")
def get_student_by_id(student_id : int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"error message" : "Student not found!"}

# Route 3 → Filter by marks (Query Parameter)

@app.get("/students/filter/")
def filter_students(min_marks : int):
    result = []
    
    for student in students:
        if student["marks"] >= min_marks:
            result.append(student)
    return result 

# Route 4 → Get topper

@app.get("/topper")
def get_topper():
    topper = max(students, key=lambda x : x["marks"])
    return topper

# Route 5 → Subject-wise students

@app.get("/subject/{subject_name}")
def get_subject_student(subject_name : str):
    result = []
    for student in students:
        if student["subject"].lower() == subject_name.lower():
            result.append(student)
    if not result:
        return {"error message" : "no result found"}
    return result