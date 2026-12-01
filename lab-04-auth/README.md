# Lab 4: Authentication, Hashing & Protected Routes
Implemented security by using Werkzeug Security to hash passwords, used JSON web tokens to authenticate users and admins, and used the @token_required decorator to protect API endpoints only allowing authorized roles access. 

## How to Run
URL: http://127.0.0.1:5000

## Database Model
### Users
id: integer, primar key, unique <br>
username: string, primary key, unique, required <br>
password_hash: string, required <br>
role: string, default=user, not required 


## Endpoints
####  `GET /api/auth/register`
* Registers a user
* Hashes the user's password

#### `POST /api/auth/login`
* Verifies username and password
* Token is generated after verification

#### `GET /api/auth/profile`
* Allows current authenticated users access to their profile
* Access is allowed with user token

#### `GET /api/admin/system-stats`
* Allows current authenticated admins access to the total number of users
* Access is allowed with admin token


