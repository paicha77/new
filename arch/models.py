from sqlalchemy import ForeignKey
from ext import db, login_manager
from flask_login import UserMixin

class BaseModel:
    def create(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    @staticmethod
    def save():
        db.session.commit()


class User(db.Model, BaseModel, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer(), primary_key=True)
    username = db.Column(db.String())
    password = db.Column(db.String())
    role = db.Column(db.String(), default="Guest")


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)


class Arch(db.Model, BaseModel):
    __tablename__ = "archs"

    id = db.Column(db.Integer(), primary_key=True)
    title = db.Column(db.String(), nullable=False)
    text = db.Column(db.String(), nullable=False)
    full_text = db.Column(db.Text(), nullable=False)
    image = db.Column(db.String(), default="default_image.jpg")

class Architect(db.Model, BaseModel):
    __tablename__ = "architects"

    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(), nullable=False)
    text = db.Column(db.String(), nullable=False)
    bio = db.Column(db.Text(), nullable=False)
    image = db.Column(db.String(), default="default_architect.jpg")


class GeorgianBuilding(db.Model, BaseModel):
    __tablename__ = "georgian_buildings"

    id = db.Column(db.Integer(), primary_key=True)
    title = db.Column(db.String(), nullable=False)
    text = db.Column(db.String(), nullable=False)
    full_text = db.Column(db.Text(), nullable=False)
    image = db.Column(db.String(), default="default_building.jpg")


class Contact(db.Model, BaseModel):
    __tablename__ = "contact"
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(), nullable=False)
    email = db.Column(db.String(), nullable=False)
    message = db.Column(db.String(), nullable=False)