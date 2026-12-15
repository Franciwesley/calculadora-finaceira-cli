_operacoes = []


def registrar(tipo, capital, taxa, tempo, juros, montante):
    _operacoes.append({
        "tipo": tipo,
        "capital": capital,
        "taxa": taxa,
        "tempo": tempo,
        "juros": juros,
        "montante": montante,
    })


def obter_operacoes():
    return list(_operacoes)


def exibir_historico():
    if not _operacoes:
        print("Nenhuma operação realizada nesta sessão.\n")
        return
    print("\n=== Histórico da sessão ===")
    for i, op in enumerate(_operacoes, start=1):
        print(
            f"{i}. {op['tipo']}: capital R$ {op['capital']:.2f}, "
            f"taxa {op['taxa']}%, tempo {op['tempo']} "
            f"-> montante R$ {op['montante']:.2f}"
        )
    print()
