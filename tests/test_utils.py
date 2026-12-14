from app.utils import calcular_posicao

def test_lista_vazia():
    operacao = []

    resultado = calcular_posicao(operacao)

    assert resultado == {"quantidade": 0, "preco_medio": 0.0, "total_investido": 0.0, "lucro_realizado": 0.0}

def test_uma_compra():
    operacao = [
        {
            "tipo": "compra",
            "quantidade": 10,
            "preco_unitario": 20.0
        } 
    ]

    resultado = calcular_posicao(operacao)

    assert resultado == {"quantidade": 10, "preco_medio": 20.0, "total_investido": 200.0, "lucro_realizado": 0.0}

def test_duas_compras():
    operacao = [
        {
            "tipo": "compra",
            "quantidade": 10,
            "preco_unitario": 20.0
        },

        {
            "tipo": "compra",
            "quantidade": 10,
            "preco_unitario": 30.0
        }
    ]

    resultado = calcular_posicao(operacao)

    assert resultado == {"quantidade": 20, "preco_medio": 25.0, "total_investido": 500.0, "lucro_realizado": 0.0}

def test_venda_com_lucro():
    operacao = [
        {
            "tipo": "compra",
            "quantidade": 10,
            "preco_unitario": 20.0
        },
        
        {
            "tipo": "venda",
            "quantidade": 5,
            "preco_unitario": 30.0
        }
    ]

    resultado = calcular_posicao(operacao)

    assert resultado == {"quantidade": 5, "preco_medio": 20.0, "total_investido": 100.0, "lucro_realizado": +50.0}

def test_venda_com_prejuizo():
    operacao = [
        {
            "tipo": "compra",
            "quantidade": 10,
            "preco_unitario": 20.0
        },
            
        {
            "tipo": "venda",
            "quantidade": 5,
            "preco_unitario": 15.0
        }
    ]
    
    resultado = calcular_posicao(operacao)
    
    assert resultado == {"quantidade": 5, "preco_medio": 20.0, "total_investido": 100.0, "lucro_realizado": -25.0}

def test_vende_tudo():
    operacao = [
        {
            "tipo": "compra",
            "quantidade": 10,
            "preco_unitario": 20.0
        },
                
        {
            "tipo": "venda",
            "quantidade": 10,
            "preco_unitario": 25.0
        }
    ]
        
    resultado = calcular_posicao(operacao)
        
    assert resultado == {"quantidade": 0, "preco_medio": 0.0, "total_investido": 0.0, "lucro_realizado": +50.0}