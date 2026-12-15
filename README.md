# 📈 InvestTrack API

API REST para controle de carteira de investimentos. O usuário registra as compras e vendas de ações que fez, e a API calcula automaticamente a posição de cada ativo: **quantidade em carteira, preço médio ponderado, total investido e lucro realizado**. Construída com Flask, MongoDB e autenticação JWT, com deploy no Render e banco no MongoDB Atlas.

🔗 **API no ar:** [investtrack-1zbz.onrender.com](https://investtrack-1zbz.onrender.com)

> A API está hospedada no plano gratuito do Render, que desliga o serviço após alguns minutos sem uso. A primeira requisição depois de um período parado pode levar até um minuto para responder; as seguintes são rápidas.

---

## ⚙️ Funcionalidades

- Cadastro de usuários com senha armazenada em hash
- Login com geração de token JWT (expiração de 30 minutos)
- Registro de operações de compra e venda de ações
- Bloqueio de vendas acima da quantidade disponível em carteira
- Listagem do histórico de operações, com filtro por ativo
- Consulta da carteira completa, com a posição de cada ativo
- Consulta detalhada da posição de um ativo, incluindo o lucro realizado
- Isolamento total de dados: cada usuário acessa apenas as próprias operações
- Testes automatizados do cálculo de posição com pytest
- Collection do Postman pronta para testar todas as rotas

---

## 🧮 O cálculo da posição

O núcleo do projeto é a função `calcular_posicao`, que percorre as operações de um ativo em ordem cronológica e aplica as regras usadas por corretoras e pela Receita Federal:

- **Compra:** o preço médio é recalculado pela **média ponderada** entre o que já estava em carteira e a nova compra
  `preço médio = (qtd. atual × preço médio atual + qtd. comprada × preço da compra) ÷ (qtd. atual + qtd. comprada)`
- **Venda:** o lucro realizado é `(preço da venda − preço médio) × quantidade vendida`. A quantidade diminui e o **preço médio não muda**
- **Venda total:** quando a quantidade chega a zero, o preço médio é zerado
- **Total investido:** `quantidade × preço médio`

**Exemplo:**

| Operação | Quantidade | Preço médio | Lucro realizado |
|---|:---:|:---:|:---:|
| Compra de 10 a R$ 20,00 | 10 | 20,00 | 0,00 |
| Compra de 10 a R$ 30,00 | 20 | 25,00 | 0,00 |
| Venda de 5 a R$ 40,00 | 15 | 25,00 | 75,00 |

Resposta de `GET /carteira/PETR4` após essas operações:

```json
{
  "ticker": "PETR4",
  "quantidade": 15,
  "preco_medio": 25.0,
  "total_investido": 375.0,
  "lucro_realizado": 75.0
}
```

---

## 📐 Regras de negócio

| Situação | Status |
|---|:---:|
| Email já cadastrado no registro | `400` |
| Email ou senha incorretos no login | `401` |
| Requisição sem token, ou com token inválido ou expirado | `401` |
| Corpo da requisição inválido ou com campos faltando | `400` |
| Tipo de operação diferente de `compra` ou `venda` | `400` |
| Quantidade ou preço menor ou igual a zero | `400` |
| Venda com quantidade maior do que a disponível em carteira | `400` |
| Consulta de um ativo sem nenhuma operação registrada | `404` |

Além disso:
- O ticker é padronizado em **maiúsculas** (`petr4` e `PETR4` são o mesmo ativo)
- O login devolve a mesma mensagem para email inexistente e senha errada, para não revelar quais emails estão cadastrados
- A senha nunca é armazenada nem devolvida em texto puro

---

## 🔌 Endpoints

| Método | Rota | Protegida | Descrição |
|---|---|:---:|---|
| GET | `/` | ❌ | Mensagem de boas-vindas |
| POST | `/auth/registrar` | ❌ | Cadastra um usuário |
| POST | `/auth/login` | ❌ | Autentica e devolve o token JWT |
| POST | `/operacoes/` | ✅ | Registra uma compra ou venda |
| GET | `/operacoes/` | ✅ | Lista o histórico de operações do usuário |
| GET | `/operacoes/?ticker=PETR4` | ✅ | Lista as operações de um ativo |
| GET | `/carteira/` | ✅ | Posição de todos os ativos que o usuário ainda tem |
| GET | `/carteira/<ticker>` | ✅ | Posição detalhada de um ativo, incluindo o lucro realizado |

**Autenticação:** envie o token no header `Authorization: Bearer <token>`.

**Exemplo de operação** (`POST /operacoes/`):
```json
{
  "ticker": "PETR4",
  "tipo": "compra",
  "quantidade": 10,
  "preco_unitario": 20.0,
  "data": "2026-12-01"
}
```

---

## 🧪 Testando a API

### Com o Postman
A pasta [`postman/`](postman/) contém uma collection com todas as rotas organizadas em pastas (Auth, Operações e Carteira).

1. Importe o arquivo no Postman (**Import** → selecione o `.json`)
2. A variável `base_url` já aponta para a API no ar
3. Execute **Registrar usuário** e depois **Login**
4. Copie o `access_token` e cole na aba **Authorization** das requisições protegidas (tipo **Bearer Token**)

### Testes automatizados
O cálculo da posição é coberto por testes com pytest, incluindo lista vazia, compra única, média ponderada entre compras, venda com lucro, venda com prejuízo e venda total.

```bash
pytest
```

---

## 🛠️ Tecnologias

- Python
- Flask
- MongoDB (PyMongo) e MongoDB Atlas
- Pydantic
- PyJWT
- Werkzeug (hash de senha)
- pytest
- Gunicorn
- Render

---

## 🚀 Como executar localmente

Pré-requisitos: Python 3 e um banco MongoDB (local ou Atlas).

**1. Clone o repositório:**
```bash
git clone https://github.com/guiamorim0/InvestTrack.git
cd InvestTrack
```

**2. Crie e ative um ambiente virtual:**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
pip install pytest
```

**4. Crie um arquivo `.env` na raiz:**
```
MONGO_URI=mongodb://localhost:27017/investtrack
SECRET_KEY=sua_chave_secreta
```

**5. Suba a API:**
```bash
python run.py
```

A API fica disponível em `http://127.0.0.1:5000`.

---

## 📂 Estrutura

```
InvestTrack/
├── app/
│   ├── __init__.py              # Application Factory e conexão com o MongoDB
│   ├── decorators.py            # token_required: valida o JWT e identifica o usuário
│   ├── utils.py                 # calcular_posicao: regra de preço médio e lucro
│   ├── models/
│   │   ├── usuario.py           # UsuarioCreate, LoginPayLoad
│   │   └── operacao.py          # Operacao (com validação de tipo e valores)
│   └── routes/
│       ├── main_routes.py       # Boas-vindas
│       ├── auth_routes.py       # Registro e login
│       ├── operacao_routes.py   # Registro e listagem de operações
│       └── carteira_routes.py   # Consulta da carteira
├── tests/
│   └── test_utils.py            # Testes do cálculo de posição
├── postman/                     # Collection do Postman
├── config.py                    # Configurações lidas do .env
├── run.py                       # Ponto de entrada (desenvolvimento)
├── requirements.txt
└── .gitignore
```

---

## 🧠 Conceitos aplicados

- Application Factory e organização em Blueprints com `url_prefix`
- Autenticação com JWT e decorator personalizado que identifica o usuário pelo token
- Hash de senha com Werkzeug
- Isolamento de dados por usuário em todas as consultas (proteção contra acesso a dados de terceiros)
- Validação declarativa com Pydantic (`Literal` e `Field(gt=0)`)
- Regra de negócio isolada em função pura e coberta por testes automatizados
- Agrupamento de dados e cálculo sobre o histórico, em vez de valores armazenados
- Configuração por variáveis de ambiente
- Deploy com Gunicorn no Render e banco gerenciado no MongoDB Atlas

---

## 🏛️ Decisões de arquitetura

- **Posição calculada, não armazenada:** a quantidade, o preço médio e o lucro de cada ativo não ficam salvos no banco. São calculados a partir do histórico de operações a cada consulta. Assim, a posição nunca fica dessincronizada das operações que a originaram.
- **Operações como histórico imutável:** as operações podem ser registradas e consultadas, mas não editadas nem removidas, como um extrato. Isso evita que a remoção de uma compra antiga deixe uma venda posterior sem lastro.
- **Lógica de negócio separada da API:** o cálculo da posição é uma função pura, sem dependência de Flask ou de banco. A mesma função calcula a carteira e valida as vendas, e pode ser testada de forma isolada.
- **Identidade vinda do token:** o id do usuário é extraído do JWT assinado, nunca do corpo ou da URL da requisição. Assim, um usuário não consegue registrar ou consultar operações em nome de outro.

---

## 👤 Autor

**Guilherme Zanchetti Amorim** — Estudante de Engenharia de Software (FIAP)

- GitHub: [github.com/guiamorim0](https://github.com/guiamorim0)