from flask import Flask, jsonify, request
from models import db, User, Workout
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///workouttracker.db'
app.config["SECRET_KEY"] = "adv-web-final-2026"
db.init_app(app)

with app.app_context():
    db.create_all()

from auth import auth, token_required
app.register_blueprint(auth) 

#add a workout
@app.route("/api/workouts", methods=['POST'])
@token_required
def add_workout(current_user):
    data = request.get_json()
    if not data:
        return jsonify({"error": "missing JSON request body"}), 400
    if "exercise" not in data or "date" not in data or "duration" not in data or "title" not in data:
        return jsonify({"error": "missing exercise, date, title or duration fields"}), 422
    if not isinstance(data.get("duration"), int):
        return jsonify({"error": "duration must be a whole number"}), 422
    workout = Workout(user_id=current_user.id,title=data["title"],exercise=data["exercise"], date=data["date"], duration=data["duration"])
    db.session.add(workout) 
    db.session.commit() 
    return jsonify({"success": "workout added"}), 201 

#get workouts: admins get all workouts, users get their own
@app.route("/api/workouts", methods=["GET"])
@token_required
def get_workouts(current_user):
    if current_user.role != "admin":
        workouts = Workout.query.filter_by(user_id=current_user.id).all() 
        return jsonify({"workouts": [workout.to_dict() for workout in workouts]}), 200 
    total_num_users=User.query.count() 
    all_workouts= Workout.query.all()
    return jsonify({"workouts": [workout.to_dict() for workout in all_workouts], "total_users": (total_num_users)}), 200

#get user profile and return user info
@app.route("/api/auth/profile", methods=["GET"])
@token_required 
def get_profile(current_user):
    return jsonify({"message": "access to profile authorized", "user": current_user.to_dict()}), 200

#users can update their own workouts, admins can update all
@app.route("/api/workouts/<int:workout_id>", methods=["PUT"])
@token_required
def update_workout(current_user, workout_id):
    workout = Workout.query.get(workout_id)
    data = request.get_json() 
    if not workout:
        return jsonify({"error": f"workout not found"}), 404
    if not data: 
        return jsonify({"error": "missing JSON request body"}), 400
    if workout.user_id != current_user.id and current_user.role != "admin":
        return jsonify({"error": "must be an authorized user or admin to update workout"}), 403
    if "exercise" not in data or "duration" not in data or "title" not in data or "date" not in data:
        return jsonify({"error": "missing title, exercise, date, or duration fields"}), 422
    if not isinstance(data.get("duration"), int):
        return jsonify({"error": "duration must be a whole number"}), 422

    workout.exercise=data["exercise"]
    workout.duration=data["duration"]
    workout.date=data["date"]
    workout.title=data["title"]
    db.session.commit() 
    return jsonify({"success": f"workout {workout_id} updated", "workout": workout.to_dict() }), 200

#only owners of a workout can delete it
@app.route("/api/workouts/<int:id>", methods=["DELETE"])
@token_required
def delete_workout(current_user,id):
    workout = Workout.query.get(id) 
    if not workout:
     return jsonify({"error": f"workout not found"}), 404
    if workout.user_id != current_user.id:
     return jsonify({"error": "only the owner of a workout can delete it"}), 403
    db.session.delete(workout)
    db.session.commit()
    return jsonify({"success": f"workout deleted" }), 200

if __name__ == "__main__": 
    app.run(debug=True, port=5000)     
 
         






