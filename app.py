from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu site com CSS",
        mensagem="Catarina e Nicholas fornicaram no mato do parcão por 40 minutos!",
        autor="Otho Becker!"
    )

if __name__ == "__main__":
    app.run(debug=True)