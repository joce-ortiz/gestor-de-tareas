from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for
from models import Tarea
import db

app = Flask(__name__)

@app.route("/")
def home():
    todas_las_tareas = db.session.query(Tarea).all()
    for i in todas_las_tareas:
        print(i)
    return  render_template("index.html", lista_de_tareas=todas_las_tareas)

@app.route("/crear-tarea" , methods=["POST"])
def crear():
    fecha_str = request.form["fecha_limite"]
    fecha_limite = datetime.strptime(fecha_str, '%Y-%m-%d').date() if fecha_str else None
    categoria_str = request.form["categoria"]
    tarea = Tarea(contenido=request.form["contenido_tarea"], hecha=False, fecha_limite=fecha_limite,categoria=categoria_str)
    db.session.add(tarea)
    db.session.commit()
    return redirect(url_for("home"))

@app.route("/tarea-hecha/<id>")
def hecha(id):
    tarea = db.session.query(Tarea).filter(Tarea.id == int(id)).first()
    tarea.hecha = not(tarea.hecha)
    db.session.commit()
    return redirect(url_for("home"))

@app.route("/eliminar-tarea/<id>")
def eliminar(id):
    tarea = db.session.query(Tarea).filter(Tarea.id == int(id)).delete()
    db.session.commit()
    return redirect(url_for("home"))

@app.route("/editar-tarea/<id>")
def editar(id):
    tarea = db.session.query(Tarea).filter(Tarea.id == int(id)).first()
    if tarea:
        return render_template("editar.html", tarea=tarea)
    else:
        return "Tarea no encontrada", 404

@app.route("/actualizar-tarea/<id>", methods=["POST"])
def actualizar(id):
    tarea = db.session.query(Tarea).filter(Tarea.id == int(id)).first()
    if tarea:
        tarea.contenido = request.form["contenido_tarea"]
        fecha_str = request.form["fecha_limite"]
        tarea.fecha_limite = datetime.strptime(fecha_str, '%Y-%m-%d').date() if fecha_str else None
        categoria_str = request.form["categoria"]
        tarea.categoria = categoria_str
        db.session.commit()
        return redirect(url_for("home"))
    else:
        return "Tarea no encontrada", 404

if __name__ == "__main__":
    db.Base.metadata.create_all(bind=db.engine)
    app.run(debug=True)