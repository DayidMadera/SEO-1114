from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)
LEADS_FILE = "leads.csv"


if not os.path.exists(LEADS_FILE):
    with open(LEADS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["nombre", "correo", "interes"])


@app.route("/")
def indexa():

    version = "A" 
    return render_template("index.html", version=version)

@app.route("/enviar", methods=["POST"])
def enviar():
    nombre = request.form.get("nombre")
    correo = request.form.get("correo")
    interes = request.form.get("interes")
    

    if nombre and correo and interes:
        with open(LEADS_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow([nombre, correo, interes])
            
    return redirect("/gracias")

@app.route("/gracias")
def gracias():
    return render_template("gracias.html")

if __name__ == "__main__":
    app.run(debug=True)

