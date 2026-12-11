def calcular_posicao(operacoes: list) -> dict:
    quantidade = 0
    preco_medio = 0.0
    lucro = 0.0

    for operacao in operacoes:
        if operacao["tipo"] == "compra":
            custo_anterior = quantidade * preco_medio
            custo_novo = operacao["quantidade"] * operacao["preco_unitario"]
            quantidade = quantidade + operacao["quantidade"]
            preco_medio = (custo_anterior + custo_novo) / quantidade

        elif operacao["tipo"] == "venda":
            preco_venda = operacao["preco_unitario"]
            qtd_vendida = operacao["quantidade"]

            lucro += (preco_venda - preco_medio) * qtd_vendida

            quantidade -= qtd_vendida

            if quantidade == 0:
                preco_medio = 0.0

    return {
        "quantidade": quantidade,
        "preco_medio": round(preco_medio, 2),
        "total_investido": round(quantidade * preco_medio, 2),
        "lucro_realizado": round(lucro, 2)
    }