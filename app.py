from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)
LEADS_FILE = "leads.csv"

# Crea el archivo leads.csv con encabezados si no existe
if not os.path.exists(LEADS_FILE):
    with open(LEADS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["nombre", "correo", "interes"])

@app.route("/")
def index():
    # Parámetro para el A/B testing (Paso 3). 
    # Definimos 'version' aquí para que no lance un NameError.
    version = "A" 
    return render_template("index.html", version=version)

@app.route("/enviar", methods=["POST"])
def enviar():
    # PASO 2: Recibe los campos del formulario de index.html
    nombre = request.form.get("nombre")
    correo = request.form.get("correo")
    interes = request.form.get("interes")
    
    # Validamos rápidamente que no envíen datos vacíos
    if nombre and correo and interes:
        # PASO 2: Guarda la fila en leads.csv usando el modo "a" (append)
        with open(LEADS_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow([nombre, correo, interes])
            
    return redirect("/gracias")

@app.route("/gracias")
def gracias():
    return render_template("gracias.html")

if __name__ == "__main__":
    app.run(debug=True)

