from flask import Blueprint, session, render_template


painel_bp = Blueprint("painel", __name__, url_prefix="/painel")


@painel_bp.route("/painel", methods=["GET", "POST"])
def painel():
    atendente = session.get("usuario")

    return render_template("painel/painel.html", atendente=atendente)

@painel_bp.route("/assumir_chamado", methods=["POST"])
def assumir_chamado():
    print("Assumindo Chamado...")
    return render_template("painel/painel.html")

@painel_bp.route("finalizar_chamado", methods=["POST"])
def finalizar_chamado():
    print("Finalizando Chamado...")
    return render_template("painel/painel.html")

@painel_bp.route("/anexar_arquivo", methods=["GET", "POST"])
def anexar_arquivo():
    print("Anexando Arquivo...")    
    return render_template("painel/painel.html")

@painel_bp.route("/enviar_mensagem", methods=["GET", "POST"])
def enviar_mensagem():
    print("Enviando Mensagem...")
    return render_template("painel/painel.html")
