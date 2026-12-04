"""Exemplo didático de login com consulta SQL parametrizada.

A comparação direta de senhas é intencionalmente simplificada para o laboratório;
não use este exemplo como autenticação de produção.
"""

import sqlite3
from contextlib import closing


def login(username, password):
    with closing(sqlite3.connect("lab.db")) as connection:
        cursor = connection.cursor()
        query = "SELECT * FROM users WHERE username = ? AND password = ?"
        cursor.execute(query, (username, password))
        user = cursor.fetchone()

    return user is not None
