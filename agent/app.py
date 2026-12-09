import logging
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().with_name("banco_de-dados.db")


def fazer_login(usuario: str, senha: str) -> str:
    """Autentica um usuário sem interpolar dados na consulta SQL."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    try:
        conexao = sqlite3.connect(DB_PATH)
        try:
            resultado = conexao.execute(
                "SELECT 1 FROM usuarios "
                "WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            ).fetchone()
        finally:
            conexao.close()
    except sqlite3.Error:
        # Registra detalhes apenas no log do servidor; não os expõe ao usuário.
        logging.exception("Falha ao consultar o banco durante a autenticação")
        return "Acesso Negado."

    return "Acesso Permitido!" if resultado else "Acesso Negado."
