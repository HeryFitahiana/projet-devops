from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def accueil():
    return "<h1>Bonjour DevOps !</h1><p>Mon application Flask fonctionne.</p>"


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
