from ext import app, db
from flask import render_template, redirect, flash, request
from forms import RegisterForm, ArchForm, LoginForm
from models import Arch, Architect, GeorgianBuilding, User, Contact
from flask_login import login_user, logout_user, login_required
from os import path

@app.route("/")
def home():
    archs = Arch.query.all()
    architects = Architect.query.all()
    georgian_buildings = GeorgianBuilding.query.all()

    return render_template(
        "index.html",
        archs=archs,
        architects=architects,
        georgian_buildings=georgian_buildings
    )

@app.route("/architects/<int:architect_id>")
def architect_detail(architect_id):
    architect = Architect.query.get(architect_id)

    if architect:
        return render_template(
            "architects.html",
            architect=architect
        )

    return "Architect Not Found"

@app.route("/best-buildings/<int:building_id>")
def building(building_id):
    building = Arch.query.get(building_id)

    if building:
        return render_template(
            "best_buildings.html",
            building=building
        )

    return "Building Not Found"

@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter(User.username == form.username.data).first()
        if user and user.password == form.password.data:
            login_user(user)
            flash("you are in bradar")
            return redirect("/")
    return render_template("login.html", form=form)

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = User(username=form.username.data,
                        password=form.password.data)
        new_user.create()
        flash("you are in bradar")
        return redirect("/")
    return render_template("register.html", form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect("/")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        if not name or not email or not message:
            flash("All fields are required!")
            return redirect("/contact")

        new_contact = Contact(
            name=name,
            email=email,
            message=message
        )

        db.session.add(new_contact)
        db.session.commit()

        flash("Message sent successfully!")
        return redirect("/contact")

    return render_template("contact.html")

@app.route("/georgian-buildings/<int:georgian_id>")
def georgian_building_detail(georgian_id):
    georgian = GeorgianBuilding.query.get(georgian_id)

    if georgian:
        return render_template(
            "georgian_building.html",
            georgian=georgian
        )

    return "Georgian Building Not Found"



@app.route("/add_arch", methods=["GET", "POST"])
@login_required
def add_movie():
    form = ArchForm()
    if form.validate_on_submit():
        new_arch = Arch(title=form.title.data, text=form.text.data)

        # add to database
        new_arch.create()
        flash("added")
        return redirect("/")
    return render_template("add_arch.html", form=form)


app.run(debug=True)