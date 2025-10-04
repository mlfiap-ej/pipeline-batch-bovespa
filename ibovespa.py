with open('carteira_ibov.txt') as fp:
    tmp = fp.read().splitlines()

ativos_ibovespa = " ".join(tmp)