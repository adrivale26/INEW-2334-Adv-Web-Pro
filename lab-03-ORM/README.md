## Lab 3: Relational Persistence with Flask-SQLAlchemy
A Flask REST API that stores departments and their employees in a SQLite database using Flask-SQLAlchemy. 

## Tech Stack
- Python
- Flask
- Flask-SQLAlchemy
- SQLite

## Database Models
### Department Model
id: integer, primary key <br>
name: string, required <br>
location: string
employees: one-to-many relationship <br>
### Employee Model
id: integer, primary key <br>
name: string, required <br>
email: string, unique <br>
role: role <br>
department_id: integer, foreign key<br>

## Endpoints
 
| Method | Route | Description | Success | Errors |
|--------|-------|-------------|---------|--------|
| GET | `/api/departments` | Returns all departments with their employees and a count | 200 | none |
| POST | `/api/departments` | Creates a department; `name` and `location` are required | 201 | 422 for a missing or empty field, 409 if the name already exists |
| DELETE | `/api/departments/<dept_id>` | Deletes a department and its employees | 200 | 404 if not found |
| GET | `/api/employees` | Returns all employees and a total count | 200 | none |
| POST | `/api/departments/<dept_id>/employees` | Adds an employee to a department; `name`, `email` and `role` are required | 201 | 404 if the department is not found, 422 for a missing or empty field, 409 if the email already exists |
 
## Running the App
```bash
pip install flask flask-sqlalchemy
python app.py or python3 app.py

```
Create a department:
 
```http
POST /api/departments
Content-Type: application/json
 
 Example Payload: 
{"name": "Engineering", "location": "Building A"}
```
Add an employee to department 1:
 
```http
POST /api/departments/1/employees
 
{"name": "Jane Doe", "email": "jane@example.com", "role": "Developer"}