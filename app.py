from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "mensagem": "Ola Erlan! Seu Python no Azure esta funcionando!",
        "autor": "Fer Rosado"
    })

if __name__ == '__main__':
    app.run()
