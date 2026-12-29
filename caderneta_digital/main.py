import controller.clientes as c_clientes
from controller.erros import Dadoinvalido, FalhaNaExecucaoDoPrograma, FalhaNoBancoDeDados, NenhumCadastroEncontrado, ClienteNaoEncontrado
import sqlite3
from rich import print
from rich.panel import Panel
from rich.table import Table
from os import system

def exibir_menu():
    menu = (
        "[bold green]1[/] - Adicionar clientes :memo:\n"
        "[bold green]2[/] - Listar clientes :clipboard:\n"
        "[bold green]3[/] - Alterar cadastro de cliente :memo:\n"
        "[bold green]4[/] - Excluir cliente :no_entry:\n"
        "[bold red]0 - Sair do sistema :prohibited:[/]"
    )

    panel = Panel(menu, title="[bold yellow]CADERNETA DIGITAL", subtitle="[dim]Escolha uma das opções:[/]", border_style="blue", padding=(1, 2))

    print(panel)


def pausar():
    print()
    input("Pressione <ENTER> para continuar!")


def tabelas():
    try:
        criar_tabelas()
        print("Tabelas do banco de dados criadas com sucesso!")

    except sqlite3.Error as e:
        print(f"[ERRO] Falha interna no banco de dados: {e}")

    except Exception as e:
        print(f"[ERRO] Falha na execução do programa: {e}")


def adicionar_cliente():
    conteudo_panel = (
        "[bold green]O nome deve conter mais que duas letras.[/]\n"
        "[bold green]Não é necessário pontos e traço no CPF[/]\n"
        "[bold green]O Limite de Crédito não pode ser negativo[/]\n"
        "[bold green]O Contato é opcional, e pode ser telefone, whatsapp, email...[/]"
    )

    panel = Panel(conteudo_panel, title="[bold blue]ADICIONANDO CLIENTE[/]", subtitle="Digite corretamente as informações necessárias", border_style="yellow", padding=(1, 2))

    print(panel)

    print("[bold green]Digite o nome do cliente[/] :man_and_woman_holding_hands: ", end="")
    nome = input().strip()

    print(f"[bold green]Digite os números do CPF de {nome}[/] :clipboard: ", end="")
    cpf = input().strip()

    print(f"[bold green]Digite o limite de crédito para {nome}[/] :money_with_wings: ", end="")
    limite_credito = input().strip()

    print(f"[bold yellow]Digite o contato de {nome}[/] :telephone: ", end="")
    contato = input().strip()


    try:
        c_clientes.cadastrar_cliente(nome, cpf, limite_credito, contato)
        print(f"[bold gree]Cliente {nome} cadastrado com sucesso![/]")

    except Dadoinvalido as e:
        print(f"Digite os dados corretamente: {e}")

    except FalhaNoBancoDeDados as e:
        print(f"Falha interna no banco de dados: {e}")

    except FalhaNaExecucaoDoPrograma as e:
        print(f"Falha interna na execução do programa: {e}")

    
def alterar_cadastro():
    try:
        # Mostrar todos os cadastros
        todos_clientes = c_clientes.buscar_todos_cadastros()

        clientes_string = "\n".join(
            f"#{id_} | {nome} | CPF: {cpf} | Limite: R${limite:.2f} | Contato: {contato or '-'}" for id_, nome, cpf, limite, contato in todos_clientes
        )

        panel = Panel(clientes_string, title="[bold yellow]CLIENTES[/]", subtitle="Selecione o cliente desejado", padding=(1,2), border_style="blue")
        print(panel)
        '''for cliente in todos_clientes:
            print(cliente)'''

        # Pegar ID para alterar
        id_cliente = input("Digite o ID do cadastro a ser alterado: ")

        # Confirmar os dados
        cliente = c_clientes.buscar_cliente_por_id(id_cliente)
        print("Dados do cliente:")
        print(cliente)
        confirmacao = input("Deseja continuar?[S/N] ")

        if confirmacao not in ["S", "s"]:
            return

        # Pegar novos dados
        print("Digite os novos dados, ou pressione <ENTER> para não alterar.")

        nome = input("Digite o novo nome: ").strip()
        if nome is None:
            nome = cliente[0]

        cpf = input("Digite o novo CPF: ").strip()
        if cpf is None:
            cpf = cliente[1]

        limite_credito = input("Digite o novo limite de crédito: ").strip()
        if limite_credito is None:
            limite_credito = cliente[2]

        contato = input("Digite o novo contato: ").strip()
        if contato is None:
            contato = cliente[3]        

        # Alterar cadastro
        c_clientes.alterar_cadastro(id_cliente, nome, cpf, limite_credito, contato)
        print("Dados alterados com sucesso!")

    except NenhumCadastroEncontrado:
        print("Nenhum cliente cadastrado ainda!")

    except ClienteNaoEncontrado:
        print(f"Nenhum cliente encontrado com este ID!")

    except Dadoinvalido as e:
        print(f"Digite corretamente as informações: {e}")

    except FalhaNaExecucaoDoPrograma as e:
        print(f"Ocorreu um erro interno no sistema: {e}")

    except FalhaNoBancoDeDados as e:
        print(f"Falha no acesso ao Banco de Dados: {e}")


if __name__ == "__main__":
    while True:
        system("clear")
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()

        match opcao:
            case "1":
                system("clear")
                adicionar_cliente()
                pausar()

            case "2":
                system("clear")
                pausar()

            case "3":
                system("clear")
                alterar_cadastro()
                pausar()

            case "4":
                system("clear")
                pausar()
                pass

            case "0":
                print("[dim]Saindo do sistema...[/]")
                break

            case _:
                print("[bold red]Digite uma opção válida![/]")
                pausar()
