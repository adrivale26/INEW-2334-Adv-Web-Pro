from flask import Blueprint, current_app, jsonify, request 
from models import db, User, Workout
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
from functools import wraps
import jwt

auth = Blueprint('auth', __name__) 
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        authentication_header=request.headers.get("Authorization") 
        if not authentication_header:
            return jsonify({"error": "authentication header missing"}), 401
        if not authentication_header.startswith("Bearer"):
            return jsonify({"error": "invalid authentication header"}), 401
        parts = authentication_header.split() 
        if len(parts) != 2 or parts[0] != "Bearer":
            return jsonify({"error": "token header format is invalid. use <Bearer> token"}),401
        
        token = parts[1] 

        try: 
            payload = jwt.decode(token, current_app.config["SECRET_KEY"],algorithms=["HS256"]) 
            current_user=User.query.get(int(payload["sub"]))
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "token has expired, please log in again"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "token is invalid"}), 401

        return f(current_user, *args, **kwargs)
    return decorated

@auth.route("/api/auth/register", methods=["POST"])
def register_user(): 
    data=request.get_json(silent=True)
    if not data: 
        return jsonify({"error": "missing JSON request body"}), 400
    if not data or "username" not in data or "password" not in data:  
        return jsonify({"error": "username and password are required"}), 400
    if not isinstance(data.get("username"), str) or not data["username"].strip() or not isinstance(data["password"], str) or not data["password"].strip():
            return jsonify({"error": "username or password must be a string and cannot be empty"}), 422
    if User.query.filter_by(username=data["username"]).first(): 
        return jsonify({"error": "username already exists"}), 409

    hashed_password = generate_password_hash(data["password"], method="pbkdf2:sha256")
    new_user = User(username=data["username"], 
    password_hash=hashed_password, 
    role="user")

    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "user successfully created"}), 201


@auth.route("/api/auth/login", methods=["POST"])
def user_login():
    data=request.get_json(silent=True)
    if not data: 
        return jsonify({"error": "missing JSON request body"}), 400
    if not data or not "username" in data or not "password" in data: 
        return jsonify({"error": "username and password required"}), 400
    if not isinstance(data.get("username"), str) or not data["username"].strip() or not isinstance(data["password"], str) or not data["password"].strip():
            return jsonify({"error": "username or password must be a string and cannot be empty"}), 422

    user=User.query.filter_by(username=data["username"]).first()
    if not user or not check_password_hash(user.password_hash, data["password"]):
        return jsonify({"error": "username or password are invalid"}), 401

    token_payload= {
        "sub": str(user.id),
        "name": user.username,
        "role": user.role,
        "exp": datetime.now(timezone.utc) + timedelta(hours=1)
    }
    token=jwt.encode(token_payload, current_app.config["SECRET_KEY"], algorithm="HS256")
    return jsonify({"token": token, "token_type": "Bearer"}), 200





        
