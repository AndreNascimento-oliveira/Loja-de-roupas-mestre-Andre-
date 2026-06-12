from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

import sqlite3

app = Flask(__name__)
app.secret_key = "Sistema-Loja-Roupas"


# ==================================================
# CONEXÃO COM BANCO
# ==================================================
def conectar():
    conn = sqlite3.connect("bd-loja-andre.db")
    conn.row_factory = sqlite3.Row
    return conn


# ==================================================
# LOGIN
# ==================================================
@app.route("/")
def index():
    return redirect(url_for("login.html"))


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["senha"]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM usuario
            WHERE email = ?
            AND senha = ?
        """, (email, senha))

        usuario = cursor.fetchone()

        conn.close()

        if usuario:

            session["admin"] = usuario["nome"]

            flash(
                "Login realizado com sucesso!",
                "success"
            )

            return redirect(url_for("dashboard"))

        flash(
            "Usuário ou senha inválidos!",
            "danger"
        )

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.clear()

    flash(
        "Logout realizado com sucesso!",
        "success"
    )

    return redirect(url_for("login"))


# ==================================================
# DASHBOARD
# ==================================================
@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect(url_for("login"))

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM Clientes")
    total_clientes = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usuario")
    total_usuarios = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM vendas")
    total_vendas = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        total_clientes=total_clientes,
        total_usuarios=total_usuarios,
        total_vendas=total_vendas
    )


# ==================================================
# CLIENTES
# ==================================================
@app.route("/clientes")
def clientes():

    if "admin" not in session:
        return redirect(url_for("login"))

    conn = conectar()

    clientes = conn.execute("""
        SELECT *
        FROM Clientes
        ORDER BY nome
    """).fetchall()

    conn.close()

    return render_template(
        "clientes.html",
        clientes=clientes
    )


# ==================================================
# USUÁRIOS
# ==================================================
@app.route("/usuarios")
def usuarios():

    if "admin" not in session:
        return redirect(url_for("login"))

    conn = conectar()

    usuarios = conn.execute("""
        SELECT *
        FROM usuario
        ORDER BY nome
    """).fetchall()

    conn.close()

    return render_template(
        "usuarios.html",
        usuarios=usuarios
    )


# ==================================================
# CATEGORIAS
# ==================================================
@app.route("/categorias")
def categorias():

    if "admin" not in session:
        return redirect(url_for("login"))

    conn = conectar()

    categorias = conn.execute("""
        SELECT *
        FROM categorias
        ORDER BY nome
    """).fetchall()

    conn.close()

    return render_template(
        "categorias.html",
        categorias=categorias
    )


# ==================================================
# VENDAS
# ==================================================
@app.route("/vendas")
def vendas():

    if "admin" not in session:
        return redirect(url_for("login"))

    conn = conectar()

    vendas = conn.execute("""
        SELECT *
        FROM vendas
        ORDER BY id_vendas DESC
    """).fetchall()

    conn.close()

    return render_template(
        "vendas.html",
        vendas=vendas
    )

@app.route('/contato')
def contato():
    return render_template('contato.html')

# ==================================================
# PRODUTOS
# ==================================================
@app.route("/produtos")
def produtos():

    if "admin" not in session:
        return redirect(url_for("login"))

    return render_template("produtos.html")


# ==================================================
# ESTOQUE
# ==================================================
@app.route("/estoque")
def estoque():

    if "admin" not in session:
        return redirect(url_for("login"))

    return render_template("estoque.html")


# ==================================================
# RELATÓRIOS
# ==================================================
@app.route("/relatorios")
def relatorios():

    if "admin" not in session:
        return redirect(url_for("login"))

    return render_template("relatorios.html")


# ==================================================
# CONFIGURAÇÕES
# ==================================================
@app.route("/configuracoes")
def configuracoes():

    if "admin" not in session:
        return redirect(url_for("login"))

    return render_template("configuracoes.html")


# ==================================================
# ERRO 404
# ==================================================
@app.errorhandler(404)
def erro404(error):
    return render_template("404.html"), 404


# ==================================================
# ERRO 500
# ==================================================
@app.errorhandler(500)
def erro500(error):
    return render_template("500.html"), 500


# ==================================================
# INICIAR SERVIDOR
# ==================================================
if __name__ == "__main__":
    app.run(debug=True)

    