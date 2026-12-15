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
