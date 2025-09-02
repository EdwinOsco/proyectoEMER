from flask import Flask

app= Flask(__name__)
@app.route("/usuario/<nombre>")
def perfil_usuario(nombre):
    return f"Perfil de: <strong>{nombre}</strong>"

@app.route("/post/<id>")
def ver_post(id):
    return f"Mostrando el Post: <strong><em>{id}</em></strong>"

@app.route("/categoria/<categoria>/<producto>")
def ver_categoria(categoria, producto):
    return f"categoria: <strong>{categoria}</strong>\nProducto: <strong>{producto}</strong>"

if __name__ == "__main__":
    app.run(debug=True)