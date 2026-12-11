from models.atendente import Atendente


def validar_login(usuario: str, senha: str):

    if not usuario or not senha:
        return False, "Todos os campos devem estar preenchidos.", "erro"

    if len(senha) < 8:
        return False, "Tamanho da senha inválido.", "erro"

    busca = Atendente.buscar(usuario, senha)
    if not busca:
        return False, "Usuário não encontrado.", "erro"
    

    return True, "Login ok!", "sucesso"
