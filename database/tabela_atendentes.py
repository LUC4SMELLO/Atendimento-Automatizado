from database.banco_dados_principal import conectar_banco_dados_principal
from constants.banco_dados import TABELA_ATENDENTES


def criar_tabela_atendentes():

    conexao = conectar_banco_dados_principal()
    cursor = conexao.cursor()

    cursor.execute(
        f"""
        CREATE TABLE IF NOT EXISTS {TABELA_ATENDENTES} (
        id INTEGER PRIMARY KEY,
        usuario VARCHAR(50),
        senha VARCHAR(50),
        status VARCHAR(50)
        )
        """
    )

    conexao.commit()
    conexao.close()
