from flask import Flask

app = Flask(__name__)

@app.route("/cadena/<string:nombre>")
def demo_cadena(nombre):
    return f"String: {nombre} => Tipo:{type(nombre).__name__}"

@app.route("/entero/<int:numero>")
def demo_numero(numero):
    return f"Numero: {numero} => Tipo:{type(numero).__name__}"

@app.route("/decimal/<float:numero>")
def demo_decimal(numero):
    return f"Decimal: {numero} => Tipo:{type(numero).__name__}"

@app.route("/ruta/<path:ruta>")
def demo_ruta(ruta):
    return f"Ruta: {ruta}"

if __name__ == "__main__":
    app.run(debug=True)