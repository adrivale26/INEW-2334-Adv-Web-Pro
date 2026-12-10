# INEW-2334-Adv-Web
> Labs and projects for building a REST API with Python and Flask, from routing basics through database models and JWT authentication.



## Tech Stack
| [Python](https://www.python.org/) | Main programming language | <br>
| [Flask](https://flask.palletsprojects.com/) | Framework | <br>
| [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) | ORM layer for defining models and querying the database | <br>
| [SQLite](https://www.sqlite.org/) | File-based database for local development | <br>
| [JWT](https://jwt.io/) | Authentication and Route Protection | <br>
| [Thunder Client](https://www.thunderclient.com/) | Testing API endpoints | <br>

## Repo Structure
```
.
├── finalproject
├── lab-01-routing
├── lab-02-testing
├── lab-03-ORM
├── lab-04-auth
├── midterm-api
└── README.MD
```


## Getting Started
 
1. **Clone the repository**
   ```bash
   git clone https://github.com/adrivale26/INEW-2334-Adv-Web-Pro.git
   cd your-repo
   ```
 
2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS/Linux
   venv\Scripts\activate         # Windows
   ```
 
3. **Install dependencies** (from inside the subfolder you want to run)
   ```bash
   pip install -r requirements.txt
   ```
 
4. **Run the app**
   ```bash
   flask run
   ```