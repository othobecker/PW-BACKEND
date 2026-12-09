from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

cadastros = []

NOMES_CURSOS = {
    "web": "Programação Web",
    "ia": "Inteligência Artificial",
    "design": "Design"
}


@app.route("/")
def inicio():
    return redirect(url_for("cadastro"))


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        idade = request.form["idade"]
        curso = request.form["curso"]

        return render_template(
            "resultado.html",
            nome = nome,
            email=email,
            idade=idade,
            curso=curso
        )
    return render_template("cadastro.html")

if __name__ == "__main__":
    app.run(debug=True)