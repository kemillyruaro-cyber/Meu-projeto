from flask import Flask, render_template

app = Flask(__name__)

@app.route("/loja")
def loja():
    produtos = [
        {"nome": "Camiseta", "estoque": 10},
        {"nome": "Calça", "estoque": 5},
        {"nome": "Tênis", "estoque": 0},
        {"nome": "Boné", "estoque": 0},
        {"nome": "Jaqueta", "estoque": 3},
        ]
    return render_template("index.html", produtos=produtos)


if __name__ == "__main__":
    app.run(debug=True)