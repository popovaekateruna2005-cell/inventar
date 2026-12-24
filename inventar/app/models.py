from datetime import datetime
from app import db

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    appliances = db.relationship("Appliance", backref="category")

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    appliances = db.relationship("Appliance", backref="room")

class Appliance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    brand = db.Column(db.String(100))
    model = db.Column(db.String(100))
    price = db.Column(db.Integer)
    status = db.Column(db.String(50), default="В работе")
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"))
    room_id = db.Column(db.Integer, db.ForeignKey("room.id"))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)