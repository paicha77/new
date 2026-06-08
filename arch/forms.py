from flask_wtf import FlaskForm
from wtforms.fields import (StringField, PasswordField, IntegerField,
                            DateField, RadioField, SelectField,
                            SubmitField)
from wtforms.validators import DataRequired, equal_to, length
from flask_wtf.file import FileField, FileRequired, FileSize, FileAllowed



class RegisterForm(FlaskForm):
    username = StringField("Enter Username", validators=[
        DataRequired()
    ])
    password = PasswordField("Enter Password", validators=[
        DataRequired(),
        length(min=6, max=24),
    ])
    confirm_password = PasswordField("Confirm Password", validators=[
        DataRequired(),
        equal_to("password", message="პაროლები არ ემთხვევა")
    ])

    register = SubmitField("Register")


class LoginForm(FlaskForm):
    username = StringField()
    password = PasswordField()

    login = SubmitField("Log In")

class ArchForm(FlaskForm):
    title = StringField("Enter Arch Title")
    image = FileField("Upload Arch poster")
    text = StringField("Enter Arch Text")
    full_text = StringField("Enter Arch Full Text")

    submit = SubmitField("Add arch")

class ArchitectForm(FlaskForm):
    name = StringField("Name")
    text = StringField("Short Description")
    bio = StringField("Biography")
    image = FileField("Image")

    submit = SubmitField("Add Architect")

class GeorgianBuildingForm(FlaskForm):
    title = StringField("Title")
    text = StringField("Short Description")
    full_text = StringField("Full Text")
    image = FileField("Image")

    submit = SubmitField("Add Building")