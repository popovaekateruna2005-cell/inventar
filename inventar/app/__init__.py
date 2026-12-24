import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    os.makedirs(os.path.join(os.path.dirname(__file__), "..", "instance"), exist_ok=True)

    db.init_app(app)

    from app.routes import bp
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()
        if not Category.query.first():
            for name in ["Холодильники", "Стиральные машины", "Кухонная техника", "Мелкая техника", "Климатическая техника", "ТВ и аудио"]:
                db.session.add(Category(name=name))
            for name in ["Кухня", "Ванная", "Гостиная", "Спальня", "Коридор"]:
                db.session.add(Room(name=name))
            db.session.commit()
    return app

from app.models import Category, Room