from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ──────────────────────────────────────────
#  BASE DE DATOS FALSA  (lista en memoria)
#  Se reinicia cada vez que reinicias Flask
# ──────────────────────────────────────────
productos = [
    {"id": 1, "nombre": "Cuaderno", "cantidad": 50, "precio": 50.000, "marca": "Norma"},
    {"id": 2, "nombre": "Lapiz", "cantidad": 30, "precio": 87.000, "marca": "numero 2"},
    {"id": 3, "nombre": "Saca Puntas", "cantidad": 20, "precio": 35.000, "marca": "Saca puntas"},
    {"id": 4, "nombre": "Lapiceros", "cantidad": 20, "precio": 90.000, "marca": "kilometrico"},
    {"id": 5, "nombre": "Marcadores", "cantidad": 20, "precio": 120.000, "marca": "Sharpie"},
    {"id": 6, "nombre": "Reglas", "cantidad": 20, "precio": 65.557, "marca": "super reglas"},
    {"id": 7, "nombre": "Carpetas", "cantidad": 20, "precio": 75.200, "marca": "Norma"},
    {"id": 8, "nombre": "Foamis", "cantidad": 20, "precio": 40.000, "marca": "foamisticos"},
]
siguiente_id = 9


# ── READ ──────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html", productos=productos)


# ── CREATE ────────────────────────────────
@app.route("/agregar", methods=["POST"])
def agregar():
    global siguiente_id
    productos.append({
        "id":       siguiente_id,
        "nombre":   request.form["nombre"],
        "cantidad": int(request.form["cantidad"]),
        "precio":   float(request.form["precio"]),
        "marca":   request.form["marca"]
    })
    siguiente_id += 1
    return redirect(url_for("index"))


# ── UPDATE ────────────────────────────────
@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    for p in productos:
        if p["id"] == id:
            p["nombre"]   = request.form["nombre"]
            p["cantidad"] = int(request.form["cantidad"])
            p["precio"]   = float(request.form["precio"])
            p["marca"]   = request.form["marca"]

    return redirect(url_for("index"))


# ── DELETE ────────────────────────────────
@app.route("/eliminar/<int:id>")
def eliminar(id):
    productos[:] = [p for p in productos if p["id"] != id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
