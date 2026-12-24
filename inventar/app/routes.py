from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Appliance, Category, Room

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return render_template("index.html",
                           total=Appliance.query.count(),
                           cats=Category.query.count(),
                           rooms=Room.query.count())

@bp.route("/appliances")
def appliances():
    return render_template("appliances.html",
                           items=Appliance.query.all(),
                           categories=Category.query.all(),
                           rooms=Room.query.all())

@bp.route("/appliances/add", methods=["POST"])
def add_appliance():
    db.session.add(Appliance(
        name=request.form["name"],
        brand=request.form.get("brand"),
        model=request.form.get("model"),
        price=float(request.form["price"]) if request.form.get("price") else None,
        status=request.form.get("status", "В работе"),
        category_id=request.form.get("category_id") or None,
        room_id=request.form.get("room_id") or None,
    ))
    db.session.commit()
    return redirect(url_for("main.appliances"))

@bp.route("/appliances/delete/<int:pk>")
def delete_appliance(pk):
    a = Appliance.query.get_or_404(pk)
    db.session.delete(a)
    db.session.commit()
    return redirect(url_for("main.appliances"))

@bp.route("/categories", methods=["GET", "POST"])
def categories():
    if request.method == "POST" and request.form.get("name"):
        db.session.add(Category(name=request.form["name"]))
        db.session.commit()
    return render_template("categories.html", items=Category.query.all())

@bp.route("/categories/delete/<int:pk>")
def delete_category(pk):
    c = Category.query.get_or_404(pk)
    db.session.delete(c)
    db.session.commit()
    return redirect(url_for("main.categories"))

@bp.route("/rooms", methods=["GET", "POST"])
def rooms():
    if request.method == "POST" and request.form.get("name"):
        db.session.add(Room(name=request.form["name"]))
        db.session.commit()
    return render_template("rooms.html", items=Room.query.all())

@bp.route("/rooms/delete/<int:pk>")
def delete_room(pk):
    r = Room.query.get_or_404(pk)
    db.session.delete(r)
    db.session.commit()
    return redirect(url_for("main.rooms"))