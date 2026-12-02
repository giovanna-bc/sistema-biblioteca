
import json
import os

# ==========================================
# SISTEMA DE CADASTRO DE BIBLIOTECA
# ==========================================

ARQUIVO = "biblioteca.json"

# Lista que armazena os livros
livros = []


# ==========================================
# CARREGAMENTO E SALVAMENTO JSON
# ==========================================

def carregar_livros():
    global livros

    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
                livros = json.load(arquivo)
        except (json.JSONDecodeError, OSError):
            livros = []
    else:
        livros = []


def salvar_livros():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(livros, arquivo, indent=4, ensure_ascii=False)


# ==========================================
# CADASTRO DE LIVROS
# ==========================================

def cadastrar_livro():
    print("\n===== CADASTRAR LIVRO =====")

    titulo = input("Digite o título: ").strip()
    autor = input("Digite o autor: ").strip()

    if not titulo or not autor:
        print("Erro: título e autor são obrigatórios!")
        return

    try:
        ano = int(input("Digite o ano de publicação: "))
    except ValueError:
        print("Erro: digite um ano válido!")
        return

    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponível": "Sim"
    }

    livros.append(livro)
    salvar_livros()

    print("Livro cadastrado com sucesso!")


# ==========================================
# LISTAGEM DE LIVROS
# ==========================================

def listar_livros():
    print("\n===== LISTA DE LIVROS =====")

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for i, livro in enumerate(livros, start=1):
        print(f"\nLivro {i}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Disponível: {livro['disponível']}")


# ==========================================
# BUSCA DE LIVROS
# ==========================================

def buscar_livro():
    print("\n===== BUSCAR LIVRO =====")
    print("1 - Buscar por título")
    print("2 - Buscar por autor")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        pesquisa = input("Digite o título: ").strip().lower()
        encontrados = [
            livro for livro in livros
            if pesquisa in livro["titulo"].lower()
        ]

    elif opcao == "2":
        pesquisa = input("Digite o autor: ").strip().lower()
        encontrados = [
            livro for livro in livros
            if pesquisa in livro["autor"].lower()
        ]

    else:
        print("Opção inválida!")
        return

    if encontrados:
        print("\n===== RESULTADOS =====")
        for livro in encontrados:
            print(f"\nTítulo: {livro['titulo']}")
            print(f"Autor: {livro['autor']}")
            print(f"Ano: {livro['ano']}")
            print(f"Disponível: {livro['disponível']}")
    else:
        print("Nenhum livro encontrado!")


# ==========================================
# EMPRÉSTIMO DE LIVROS
# ==========================================

def emprestar_livro():
    print("\n===== EMPRESTAR LIVRO =====")

    titulo = input("Digite o título do livro: ").strip().lower()

    for livro in livros:
        if livro["titulo"].lower() == titulo:

            if livro["disponível"] == "Sim":
                livro["disponível"] = "Não"
                salvar_livros()
                print("Empréstimo realizado com sucesso!")
            else:
                print("Este livro já está emprestado!")

            return

    print("Livro não encontrado!")


# ==========================================
# DEVOLUÇÃO DE LIVROS
# ==========================================

def devolver_livro():
    print("\n===== DEVOLVER LIVRO =====")

    titulo = input("Digite o título do livro: ").strip().lower()

    for livro in livros:
        if livro["titulo"].lower() == titulo:

            if livro["disponível"] == "Não":
                livro["disponível"] = "Sim"
                salvar_livros()
                print("Devolução realizada com sucesso!")
            else:
                print("Este livro já está disponível!")

            return

    print("Livro não encontrado!")


# ==========================================
# FUNCIONALIDADE EXTRA 1: CONTADOR
# ==========================================

def contar_livros():
    total = len(livros)

    disponiveis = sum(
        1 for livro in livros
        if livro["disponível"] == "Sim"
    )

    emprestados = sum(
        1 for livro in livros
        if livro["disponível"] == "Não"
    )

    print("\n===== RELATÓRIO DO ACERVO =====")
    print(f"Total de livros: {total}")
    print(f"Livros disponíveis: {disponiveis}")
    print(f"Livros emprestados: {emprestados}")


# ==========================================
# FUNCIONALIDADE EXTRA 2: ORDENAÇÃO
# ==========================================

def ordenar_livros():
    print("\n===== ORDENAR LIVROS =====")
    print("1 - Ordem alfabética")
    print("2 - Ordem por ano de publicação")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        livros_ordenados = sorted(
            livros,
            key=lambda livro: livro["titulo"].lower()
        )

    elif opcao == "2":
        livros_ordenados = sorted(
            livros,
            key=lambda livro: livro["ano"]
        )

    else:
        print("Opção inválida!")
        return

    print("\n===== LIVROS ORDENADOS =====")

    for livro in livros_ordenados:
        print(f"{livro['titulo']} - {livro['autor']} ({livro['ano']})")


# ==========================================
# FUNCIONALIDADE EXTRA 3: REMOVER LIVROS
# ==========================================

def remover_livro():
    print("\n===== REMOVER LIVRO =====")

    titulo = input("Digite o título do livro: ").strip().lower()

    for livro in livros:
        if livro["titulo"].lower() == titulo:
            livros.remove(livro)
            salvar_livros()
            print("Livro removido com sucesso!")
            return

    print("Livro não encontrado!")


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu():
    while True:
        print("\n" + "=" * 40)
        print("       SISTEMA DE BIBLIOTECA")
        print("=" * 40)

        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Buscar livro")
        print("4 - Emprestar livro")
        print("5 - Devolver livro")
        print("6 - Contador do acervo")
        print("7 - Ordenar livros")
        print("8 - Remover livro")
        print("9 - Sair")

        print("=" * 40)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()

        elif opcao == "2":
            listar_livros()

        elif opcao == "3":
            buscar_livro()

        elif opcao == "4":
            emprestar_livro()

        elif opcao == "5":
            devolver_livro()

        elif opcao == "6":
            contar_livros()

        elif opcao == "7":
            ordenar_livros()

        elif opcao == "8":
            remover_livro()

        elif opcao == "9":
            print("\nSistema encerrado. Até logo!")
            break

        else:
            print("Opção inválida! Tente novamente.")


# ==========================================
# INICIALIZAÇÃO DO PROGRAMA
# ==========================================

carregar_livros()
menu()
