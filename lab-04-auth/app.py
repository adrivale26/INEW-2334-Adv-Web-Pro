from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from functools import wraps
import jwt

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db' 
app.config["SECRET_KEY"] = "adv-web-pro-2026" #key for signing JWT tokens
db = SQLAlchemy(app)

#user model
class User(db.Model):
    id = db.Column(db.Integer, unique=True, primary_key=True)
    username = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(10), default="user")

    def to_dict(self):
        return {"id":self.id, "username":self.username, "role": self.role}

with app.app_context():
    db.create_all()

#Route Decorator
def token_required(f):
    @wraps(f) 
    def decorated(*args, **kwargs): 
        #checks if header exists
        authentication_header=request.headers.get("Authorization")
        if not authentication_header:
            return jsonify({"error": "authorization header is missing", "status": 401}), 401
        #checks format of header
        parts = authentication_header.split()
        if len(parts) != 2 or parts[0].lower() !="bearer":
            return jsonify({"error": "invalid token header format, use 'bearer ..token..'", "status": 401}), 401
        #try to decode + verfiy token
        token = parts[1] 
        try:
            payload = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"]) 

        #check if user exists
            current_user = User.query.get(int(payload.get("sub"))) #change user to int
            if not current_user: 
                return jsonify({"error": "user does not exist", "status": 401}), 401
        #error handlers
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "token has expired, log in again", "status": 401}), 401
        except jwt.InvalidTokenError: 
            return jsonify({"error": "invalid token", "status": 401}), 401
        return f(current_user, *args, **kwargs)
    return decorated
        
#end points
@app.route("/api/auth/register", methods=["POST"])
def register():
    data = request.get_json()
    if not data: 
        return jsonify({"error": "missing JSON request body", "status": 400}), 400 
    if "username" not in data or "password" not in data:
        return jsonify({"error": "username and password are required" }), 400
    if User.query.filter_by(username=data["username"]).first():
          return jsonify ({"error": "username already exists", "status": 409}), 409 

    #turns password into a salted hash
    hashed_password = generate_password_hash(data["password"], method="pbkdf2:sha256")
    new_user = User (
        username=data["username"],
        password_hash=hashed_password,
        role=data.get('role', 'user')
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "user successfully created"}), 201

@app.route("/api/auth/login", methods=["POST"])
def user_login():
    data = request.get_json()
    if not data: 
        return jsonify({"error": "missing JSON request body", "status": 400}), 400 
    if "username" not in data or "password" not in data:
        return jsonify({"error": "username and password are required", "status": 400}), 400

    #checks if user exists & if pw is valid
    user = User.query.filter_by(username=data["username"]).first()
    if not user or not check_password_hash(user.password_hash, data["password"]): 
        return jsonify({"error": "invalid username or password", "status": "401" }), 401

    now = datetime.now(timezone.utc)

    #signed token payload when user logs in successfully
    token_payload = {
        "sub": str(user.id), #sub always a string
        "name": user.username,
        "role": user.role,
        "iat": now,
        "exp": now + timedelta(hours=1)
    }
    #client receives signed JWT: HEADER, PAYLOAD, SIGNATURE
    token = jwt.encode(token_payload, app.config["SECRET_KEY"], algorithm="HS256")
    return jsonify({"token": token, "token_type": "Bearer"}), 200

#get user profile and return user info
@app.route("/api/auth/profile", methods=["GET"])
@token_required 
def get_user_profile(current_user):
    return jsonify({"message": "access to profile authorized", "user": current_user.to_dict()}), 200

#only allow access if role is admin, otherwise deny
@app.route("/api/admin/system-stats", methods=["GET"])
@token_required #protects endpoints
def get_system_stats(current_user):
    if current_user.role != "admin":
     return jsonify({"error": "acesss denied, admin access only", "status": 403}), 403
    return jsonify({"message": "admin access granted", "total_users": User.query.count()}), 200 #return # of users

if __name__ == "__main__":
    app.run(debug=True, port=5000)



