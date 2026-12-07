from flask import Flask, render_template

app = Flask(__name__)

@app.route("/notas")
def notas():
    boletim = [
        {"estudante": "Lucas", "nota1": 8.5, "nota2": 9.0},
        {"estudante": "Otho", "nota1": 5.0, "nota2": 6.0},
        {"estudante": "Apollo", "nota1": 3.5, "nota2": 4.0},  
        {"estudante": "Murilo", "nota1": 7.0, "nota2": 7.5}

    ]
    return render_template("notas.html", boletim=boletim)

if __name__ == "__main__":
    app.run(debug=True)
  