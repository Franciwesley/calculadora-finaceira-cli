"""Calculadora financeira CLI: menu interativo."""

from juros import juros_simples, juros_compostos
from historico import registrar, exibir_historico


def ler_numero(mensagem):
    while True:
        valor = input(mensagem).replace(",", ".")
        try:
            return float(valor)
        except ValueError:
            print("Valor inválido. Digite um número.")


def mostrar(titulo, funcao):
    capital = ler_numero("Capital inicial (R$): ")
    taxa = ler_numero("Taxa de juros (% por período): ")
    tempo = ler_numero("Tempo (períodos): ")
    try:
        juros, montante = funcao(capital, taxa, tempo)
    except ValueError as erro:
        print(f"Erro: {erro}\n")
        return
    registrar(titulo, capital, taxa, tempo, juros, montante)
    print(f"\n{titulo}")
    print(f"Juros: R$ {juros:.2f}")
    print(f"Montante: R$ {montante:.2f}\n")


def menu():
    while True:
        print("=== Calculadora Financeira ===")
        print("1 - Juros simples")
        print("2 - Juros compostos")
        print("3 - Histórico")
        print("0 - Sair do programa")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            mostrar("Juros simples", juros_simples)
        elif opcao == "2":
            mostrar("Juros compostos", juros_compostos)
        elif opcao == "3":
            exibir_historico()
        elif opcao == "0":
            print("Encerrando a calculadora. Até logo!")
            break
        else:
            print("Opção inválida.\n")


if __name__ == "__main__":
    menu()
