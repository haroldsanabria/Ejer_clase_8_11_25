from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Puedes pasar variables al HTML si quieres
    mensaje = "¡Hola desde Flask!"
    return render_template('index.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)
