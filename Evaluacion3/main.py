from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    resultado = None
    resultadoAsistencia = None
    mensajeError = None

    if request.method == 'POST':
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = int(request.form['asistencia'])

        if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70):
            mensajeError = "Las notas deben estar entre 10 y 70."
        elif not (0 <= asistencia <= 100):
            mensajeError = "La asistencia debe estar entre 0% y 100%."
        else:
            promedio = (nota1 + nota2 + nota3)/3

            if asistencia >= 75 and promedio >= 40:
                resultado = "APROBADO"
            else:
                resultado = "REPROBADO"

            resultadoAsistencia = f"Asistencia: {asistencia}%"

    return render_template('ejercicio1.html',
                           resultado = resultado,
                           promedio = promedio,
                           resultadoAsistencia = resultadoAsistencia,
                           mensajeError = mensajeError)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombreMayor = None
    cantidadMayor = None
    mensajeError = None

    if request.method == 'POST':
        nombre1 = str(request.form['nombre1'])
        nombre2 = str(request.form['nombre2'])
        nombre3 = str(request.form['nombre3'])

        if nombre1 == "" or nombre2 == "" or nombre3 == "":
            mensajeError = "Debes ingresar los tres nombres."

        elif not (nombre1.isalpha() and nombre2.isalpha() and nombre3.isalpha()):
            mensajeError = "Los nombres deben contener solo letras."

        elif (nombre1 == nombre2) or (nombre1 == nombre3) or (nombre2 == nombre3):
            mensajeError = "Los tres nombres deben ser diferentes."
        else:
            len1 = len(nombre1)
            len2 = len(nombre2)
            len3 = len(nombre3)

            if len1 > len2 and len1 > len3:
                nombreMayor = nombre1
                cantidadMayor = len1
            elif len2 > len1 and len2 > len3:
                nombreMayor = nombre2
                cantidadMayor = len2
            elif len3 > len1 and len3 > len2:
                nombreMayor = nombre3
                cantidadMayor = len3
            else:
                mensajeError = "Hay un empate entre dos o más nombres."

    return render_template(
        'ejercicio2.html',
        nombreMayor=nombreMayor,
        cantidadMayor=cantidadMayor,
        mensajeError=mensajeError)


if __name__ == '__main__':
    app.run(debug=True)
