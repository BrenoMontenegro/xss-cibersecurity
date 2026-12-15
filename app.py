import logging
from flask import Flask, render_template, request, redirect, make_response, jsonify

aplicacao = Flask(__name__)

lista_de_comentarios = []
modo_seguro = False

# Esconde do terminal as consultas automaticas a /estado (senao o terminal enche de linhas)
class FiltroSemEstado(logging.Filter):
    def filter(self, registro):
        return "/estado" not in registro.getMessage()

logging.getLogger("werkzeug").addFilter(FiltroSemEstado())

# As paginas abertas perguntam a esta rota, a cada poucos segundos, se algo mudou no servidor
@aplicacao.route("/estado")
def estado_da_aplicacao():
    return jsonify(
        modo_seguro=modo_seguro,
        total_de_comentarios=len(lista_de_comentarios),
    )

@aplicacao.route("/alternar-modo", methods=["POST"])
def alternar_modo():
    global modo_seguro
    modo_seguro = not modo_seguro

    pagina_anterior = request.form.get("pagina_atual", "/")
    return redirect(pagina_anterior)

@aplicacao.after_request
def aplicar_csp(resposta):
    if modo_seguro:
        resposta.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'"
    return resposta

@aplicacao.route("/")
def pagina_inicial():
    sessao_atual = request.cookies.get("id_sessao", "")
    return render_template("inicio.html", sessao=sessao_atual, modo_seguro=modo_seguro)

@aplicacao.route("/login", methods=["GET", "POST"])
def pagina_de_login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        resposta = make_response(redirect("/comentarios"))

        resposta.set_cookie("id_sessao", f"sessao-de-{usuario}-12345", httponly=modo_seguro)
        return resposta

    sessao_atual = request.cookies.get("id_sessao", "")
    return render_template("login.html", sessao=sessao_atual, modo_seguro=modo_seguro)

@aplicacao.route("/comentarios", methods=["GET", "POST"])
def pagina_de_comentarios():
    if request.method == "POST":
        texto_do_comentario = request.form["comentario"]
        lista_de_comentarios.append(texto_do_comentario)
        return redirect("/comentarios")

    sessao_atual = request.cookies.get("id_sessao", "")
    return render_template("comentarios.html", comentarios=lista_de_comentarios, sessao=sessao_atual, modo_seguro=modo_seguro)

@aplicacao.route("/busca")
def pagina_de_busca():
    termo_pesquisado = request.args.get("termo", "")
    sessao_atual = request.cookies.get("id_sessao", "")
    return render_template("busca.html", termo=termo_pesquisado, sessao=sessao_atual, modo_seguro=modo_seguro)

@aplicacao.route("/saudacao")
def pagina_de_saudacao():
    sessao_atual = request.cookies.get("id_sessao", "")
    return render_template("saudacao.html", sessao=sessao_atual, modo_seguro=modo_seguro)

if __name__ == "__main__":
    aplicacao.run(host="127.0.0.1", port=5000, debug=True)