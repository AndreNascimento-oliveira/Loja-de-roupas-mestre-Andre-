from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/produtos")
def produtos():
    return render_template("produtos.html")

@app.route("/categorias")
def categorias():
    return render_template("categorias.html")

@app.route("/clientes")
def clientes():
    return render_template("clientes.html")

@app.route("/usuarios")
def usuarios():
    return render_template("usuarios.html")

@app.route("/vendas")
def vendas():
    return render_template("vendas.html")

@app.route("/contato")
def contato():
    return render_template("contato.html")

if __name__ == "__main__":
    app.run(debug=True)