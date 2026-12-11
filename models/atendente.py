from database.banco_dados_principal import conectar_banco_dados_principal
from constants.banco_dados import TABELA_ATENDENTES


class Atendente():

    @staticmethod
    def inserir(usuario: str, senha: str):
        
        conexao = None
        try:
            conexao = conectar_banco_dados_principal()
            cursor = conexao.cursor()

            cursor.execute(
                f"""
                INSERT INTO {TABELA_ATENDENTES} (
                usuario,
                senha,
                status
                )
                VALUES (?, ?, ?)
                """, (
                    usuario,
                    senha,
                    "DISPONÍVEL"
                )
            )

            conexao.commit()
            conexao.close()

        finally:
            if conexao:
                conexao.close()

    @staticmethod
    def buscar(usuario: str, senha: str):

        conexao = None
        try:
            conexao = conectar_banco_dados_principal()
            cursor = conexao.cursor()

            cursor.execute(
                f"""
                SELECT id, usuario, senha
                FROM {TABELA_ATENDENTES}
                WHERE usuario = ? AND senha = ?
                """,
                    (
                        usuario,
                        senha
                    )
            )

            resultado = cursor.fetchone()

            if not resultado:
                return None

            return resultado

        finally:
            if conexao:
                conexao.close()
