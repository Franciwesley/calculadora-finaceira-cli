def juros_simples(capital, taxa, tempo):
    """Retorna (juros, montante). taxa em % por período."""
    _validar(capital, taxa, tempo)
    juros = capital * (taxa / 100) * tempo
    return juros, capital + juros


def juros_compostos(capital, taxa, tempo):
    """Retorna (juros, montante). taxa em % por período."""
    _validar(capital, taxa, tempo)
    montante = capital * (1 + taxa / 100) ** tempo
    return montante - capital, montante


def _validar(capital, taxa, tempo):
    if capital <= 0:
        raise ValueError("O capital deve ser maior que zero.")
    if taxa < 0:
        raise ValueError("A taxa não pode ser negativa.")
    if tempo <= 0:
        raise ValueError("O tempo deve ser maior que zero.")


if __name__ == "__main__":
    print(juros_simples(1000, 5, 12))
    print(juros_compostos(1000, 5, 12))
