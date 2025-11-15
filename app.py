from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            nota1 = float(request.form.get("nota1", 0))
            nota2 = float(request.form.get("nota2", 0))
            nota3 = float(request.form.get("nota3", 0))
            asistencia = float(request.form.get("asistencia", 0))

            if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70):
                error = "Las notas deben estar entre 10 y 70."
            elif not (0 <= asistencia <= 100):
                error = "La asistencia debe estar entre 0 y 100."
            else:
                promedio = (nota1 + nota2 + nota3) / 3
                estado = "APROBADO" if promedio >= 40 and asistencia >= 75 else "REPROBADO"

                resultado = {
                    "nota1": nota1,
                    "nota2": nota2,
                    "nota3": nota3,
                    "asistencia": asistencia,
                    "promedio": round(promedio, 1),
                    "estado": estado,
                }
        except ValueError:
            error = "Debes ingresar solo números en las notas y la asistencia."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    resultado = None
    error = None

    if request.method == "POST":
        nombre1 = request.form.get("nombre1", "").strip()
        nombre2 = request.form.get("nombre2", "").strip()
        nombre3 = request.form.get("nombre3", "").strip()

        if not nombre1 or not nombre2 or not nombre3:
            error = "Debes ingresar los 3 nombres."
        else:
            nombres = [
                (nombre1, len(nombre1)),
                (nombre2, len(nombre2)),
                (nombre3, len(nombre3)),
            ]
            nombre_largo, cantidad = max(nombres, key=lambda x: x[1])

            resultado = {
                "nombre": nombre_largo,
                "cantidad": cantidad,
                "todos": nombres,
            }

    return render_template("ejercicio2.html", resultado=resultado, error=error)


if __name__ == "__main__":
    app.run(debug=True)
