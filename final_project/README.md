# Workout Tracker | Final Project
## A role-based workout app for managing and logging workouts. Users can view, add, update, and delete their workouts, while admins can view and update all workouts. 

## Tech Stack
* Backend: Python, SQLAlchemy, SQLite, FLASK, JWT
* Frontend: HTML, CSS, JavaScript

## Getting Started

 1. Open the `final-project` folder using Visual Studio Code.
 2. Open the terminal and change the directory to the backend: 
 `cd backend`
 3. Activate the virtual environment: `source .venv/bin/activate` 
 4. Install the dependencies: `pip install -r requirements.txt`

 5. Run the app: `python3 app.py`  
 6. The app runs at: `http://127.0.0.1:5000/api/`

 ## Creating an admin
 The default role when creating an account is `user`. To make an `admin`, register a normal account, then change the role directly in the database.

### Project Structure
```text
final-project/
│
├── backend/
│   ├── .venv/
│   ├── instance/
│   │   └── workouttracker.db
│   ├── app.py
│   ├── auth.py
│   ├── models.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── README.md
└── thunder-collection_final_project.json
```
## Database Models
### User Model
id: integer, primary key <br>
username: string, unique, required <br>
password_hash: string, required <br>
role: required, user is the default <br>

### Workout Model
id: integer, primary key <br>
title: string, required <br>
exercise: string, required <br>
date: string, required <br>
duration: integer, required <br>

## API Endpoints
#### `POST /api/auth/register`
* Registers a new account
* Hashes user's password  <br><br>
Example: <br>
   {
    "username": "username123",
    "password": "password123"
     } 

#### `POST /api/auth/login`
* Verifes username and password
* Generates token after successful login <br> <br>


#### `GET /api/auth/profile`
* Displays username and role 

#### `GET /api/workouts`
* Displays workouts owned by the authenticated "user" role
* Displays all workouts for an authenticated "admin" role

#### `PUT /api/workouts/{id}`
* Updates a workout

#### `DELETE /api/workouts/{id}`
* Deletes a workout

## Status Codes
### Success Codes

| Code | Meaning | Used when |
|------|---------|-----------|
| `200` | OK | Login succeeds, workouts or the profile are returned, or a workout is updated or deleted |
| `201` | Created | A user is registered or a workout is created |
### Error Codes
| Code | Meaning | When it happens |
|------|---------|-----------------|
| `400` | Bad Request | The request has no JSON body, or `username` / `password` are missing |
| `401` | Unauthorized | The `Authorization` header is missing or malformed, the token is invalid or expired, or the login credentials are wrong |
| `403` | Forbidden | A user tries to update someone else's workout, or anyone other than the owner tries to delete a workout |
| `404` | Not Found | The workout ID doesn't exist |
| `409` | Conflict | The username already exists |
| `422` | Unprocessable Entity | A required field is missing or invalid: `title`, `exercise`, `date`, or `duration` (must be a whole number) on workouts, or an empty or non-string `username` or `password` |












