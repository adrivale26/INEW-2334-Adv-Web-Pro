from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import ForeignKey
db = SQLAlchemy()

class User(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    username=db.Column(db.String, unique=True, nullable=False)
    password_hash=db.Column(db.String(250), nullable=False)
    role=db.Column(db.String(100), nullable=False, default="user") 
    workouts = db.relationship('Workout', backref='user', cascade='all, delete-orphan') 
    def to_dict(self):
        return({"id": self.id, "username": self.username, "role": self.role})
    
class Workout(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    title=db.Column(db.String(255), nullable=False)
    exercise=db.Column(db.String(255), nullable=False)
    date=db.Column(db.String, nullable=False)
    duration=db.Column(db.Integer, nullable=False)
    user_id=db.Column(db.Integer, ForeignKey('user.id'),  nullable=False)

    def to_dict(self):
        return({"user_id": self.user_id, "id": self.id, "title": self.title, "exercise": self.exercise, 
                "date": self.date, "duration": self.duration, "user": self.user.username })
