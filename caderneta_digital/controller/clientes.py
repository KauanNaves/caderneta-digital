import sqlite3

import model.clientes_db as clientes_db
import controller.erros as erros


def cadastrar_cliente(nome, cpf, limite_credito, contato=None) -> None:
    try:
        # Validar dados
        if not isinstance(nome, str) or len(nome) < 2:
            raise erros.Dadoinvalido("Nome inválido!")
        nome = nome.strip()

        if not isinstance(cpf, str) or len(cpf) < 11:
            raise erros.Dadoinvalido("CPF inválido!")
        cpf = cpf.replace("-", "").replace(".", "").strip()

        try:
            limite_credito = limite_credito.replace(",", "").replace(".", "")            
            limite_credito = int(limite_credito)
        except ValueError:
            raise erros.Dadoinvalido("Limite de crédito inválido!")
        
        if limite_credito < 0:
            raise erros.Dadoinvalido("Limite de crédito inválido!")



        if not contato is None:
            if not isinstance(contato, str):
                raise erros.Dadoinvalido("Contato inválido!")

            contato = contato.strip().replace(" ", "")

        clientes_db.cadastrar_clientes(nome, cpf, limite_credito, contato)
    
    except sqlite3.Error as e:
        raise erros.FalhaNoBancoDeDados(e)

    except Exception as e:
        raise erros.FalhaNaExecucaoDoPrograma(e)      


def alterar_cadastro(id, nome, cpf, limite_credito, contato=None) -> None:
    try:
        # Validar dados
        try:
            id = int(id)
        except ValueError:
            raise erros.Dadoinvalido("Id inválido!")

        if id < 0:
            raise erros.Dadoinvalido("ID inválido!")

        if not isinstance(nome, str) or len(nome) < 2:
            raise erros.Dadoinvalido("Nome inválido!")

        if not isinstance(cpf, str) or len(cpf) != 11:
            raise erros.Dadoinvalido("CPF inválido!")

        if not isinstance(limite_credito, int) or limite_credito < 0:
            raise erros.Dadoinvalido("Limite de crédito inválido!")

        if not contato is None:
            if not isinstance(contato, str):
                raise erros.Dadoinvalido("Contato inválido!")
            contato.replace(" ", "")

        clientes_db.alterar_cadastro(id, nome, cpf, limite_credito, contato)


    except sqlite3.Error as e:
        raise erros.FalhaNoBancoDeDados(e)

    except Exception as e:
        raise erros.FalhaNaExecucaoDoPrograma(e)


def buscar_todos_cadastros():
    try:
        clientes = clientes_db.todos_clientes()
        if not clientes:
            raise erros.NenhumCadastroEncontrado()

        return clientes

    except sqlite3.Error as e:
        raise erros.FalhaNoBancoDeDados(e)

    except Exception as e:
        raise erros.FalhaNaExecucaoDoPrograma(e)


def buscar_cliente_por_id(id):
    try:
        # Validar id
        try:
            id = int(id)
        except ValueError:
            raise erros.Dadoinvalido("ID inválido!")
        
        if id < 0:
            raise erros.Dadoinvalido("ID inválido!")

        cliente = clientes_db.buscar_por_id(id)

        if not cliente:
            raise erros.ClienteNaoEncontrado()

        return cliente

    except sqlite3.Error as e:
        raise erros.FalhaNoBancoDeDados(e)

    except Exception as e:
        raise erros.FalhaNaExecucaoDoPrograma(e)

    