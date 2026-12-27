from caderneta_digital.model.tabelas import criar_tabelas
import sqlite3

def tabelas():
    try:
        criar_tabelas()
        print("Tabelas do banco de dados criadas com sucesso!")

    except sqlite3.Error as e:
        print(f"[ERRO] Falha interna no banco de dados: {e}")

    except Exception as e:
        print(f"[ERRO] Falha na execução do programa: {e}")


if __name__ == "__main__":
    tabelas()