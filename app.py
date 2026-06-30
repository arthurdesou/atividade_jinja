from flask import Flask, render_template, jsonify, request
import dados

app = Flask(__name__)

biblioteca = dados.carregar_do_arquivo()


@app.route("/")
def inicio():
    return render_template("index.html", livros=biblioteca)


@app.route("/api/livros")
def listar_api():
    return jsonify(biblioteca)


@app.route("/api/livros/<isbn>")
def pesquisar(isbn):
    for livro in biblioteca:
        if livro["isbn"] == isbn:
            return jsonify(livro)
    return jsonify({"erro": "Livro não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)