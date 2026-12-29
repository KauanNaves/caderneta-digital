# Gerenciamento dos cadastro de CLIENTES
import sqlite3

NOME_BANCO = '../caderneta_digital.db'

# Cadastrar clientes
def cadastrar_clientes(nome:str, cpf:str, limite_credito:int, contato:str|None=None):
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("""
                INSERT INTO clientes (nome, cpf, limite_credito, contato)
                VALUES (?, ?, ?, ?);
                """, (nome, cpf, limite_credito, contato))


# Alterar cadastro de cliente
def alterar_cadastro(id:int, nome:str, cpf:str, limite_credito:int, contato:str|None=None):
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("""UPDATE clientes SET
                    nome = ?, cpf = ?, limite_credito = ?, contato = ?
                    WHERE id = ?;""", (nome, cpf, limite_credito, contato, id))


# Buscar cliente por ID    
def buscar_por_id(id:int):
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT nome, cpf, limite_credito, contato FROM clientes WHERE id = ?", (id,))

        return cursor.fetchone()


# Buscar todos os clientes
def todos_clientes():
    with sqlite3.connect(NOME_BANCO) as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, nome, cpf, limite_credito, contato FROM clientes;")

        return cursor.fetchall()

    