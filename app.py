from flask import Flask, render_template

app = Flask(__name__)

@app.route("/turma")
def turma():
    alunos = ["Lucas", "Otho", "Murilo", "Arthur", "Apollo"]
    info = {
        "curso": "Programação web",
        "turno": "Manhã",
        "total": len(alunos)
    }
    return render_template("turma.html", alunos=alunos, info=info)

if __name__ == "__main__":
    app.run(debug=True)