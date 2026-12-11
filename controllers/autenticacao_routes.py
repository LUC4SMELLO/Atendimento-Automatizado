from flask import Blueprint, request, flash, session, render_template, redirect, url_for

from validators.autenticacao import validar_login
from models.atendente import Atendente


autenticacao_bp = Blueprint("autenticacao", __name__, url_prefix="/autenticacao")


@autenticacao_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        usuario = request.form.get("usuario").strip()
        senha = request.form.get("senha").strip()

        resultado, mensagem, catetoria_erro = validar_login(usuario, senha)
        if not resultado:
            flash(mensagem, catetoria_erro)
            return render_template("login/login.html")

        busca = Atendente.buscar(usuario, senha)
        if not busca:
            flash("Erro ao carregar dados do usuário.", "erro")
            return render_template("login/login.html")

        session.clear()
        session["usuario"] = busca[1]
        session["id_usuario"] = busca[0]
        return redirect(url_for("painel.painel"))

    return render_template("login/login.html")


@autenticacao_bp.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("autenticacao.login"))
