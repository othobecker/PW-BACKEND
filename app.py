from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
             "index.html",
             titulo="Bem-vindo(a)"
             autor="Otho"
    )

if __name == "__main":
    app.run(debug=True)