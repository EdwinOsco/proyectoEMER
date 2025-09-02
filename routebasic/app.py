from flask import Flask

app=Flask(__name__)

@app.route("/")
def inicio():
    return "<h1>Pagina de Inicio</h1>"

@app.route("/acerca-de")
def acerca_de():
    return "<h1>Información sobre Nosotros</h1>"

@app.route("/contacto")
def coontacto():
    return "<h1>Pagina de Contacto</h1>"

@app.route("/info")
@app.route("/informacion")
@app.route("/about")
def informacion():
    return "<h1>Pagina de Información</h1>"

if __name__=="__main__":
    app.run(debug=True)
