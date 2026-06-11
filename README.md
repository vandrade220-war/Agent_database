# Agente SQL com LangChain e Dados do Censo 2022

Projeto desenvolvido para explorar o uso de **agentes inteligentes com LangChain** na análise de dados estruturados em bancos SQL. A aplicação permite fazer perguntas em linguagem natural sobre dados do **Censo Demográfico de 2022**, enquanto o agente interpreta a solicitação, consulta o banco SQLite e retorna uma resposta organizada.

## Visão Geral

Este projeto conecta um modelo de linguagem a um banco de dados SQLite usando o `SQLDatabaseToolkit` do LangChain. A partir de uma pergunta do usuário, o agente é capaz de:

* interpretar a pergunta em linguagem natural;
* inspecionar tabelas e esquemas do banco;
* gerar consultas SQL automaticamente;
* executar as consultas no banco SQLite;
* retornar uma resposta final em formato legível;
* exibir a query SQL utilizada e os resultados intermediários.

O objetivo é demonstrar, de forma prática, como modelos de linguagem podem ser integrados a bancos relacionais para facilitar a exploração de dados por usuários técnicos e não técnicos.

## Tecnologias Utilizadas

* Python
* LangChain
* LangChain OpenAI
* LangChain Community
* SQLite
* Pandas
* SQLAlchemy
* OpenAI API

## Estrutura do Projeto

```text
.
├── agente_de_buscas.py
├── csv_to_db.py
├── normalizacao_saida.py
├── ibge_censo_2022.db
├── requirements.txt
└── README.md
```

## Descrição dos Arquivos

### `agente_de_buscas.py`

Arquivo principal do projeto. Ele configura o modelo de linguagem, conecta o banco SQLite, cria o toolkit SQL e executa o agente responsável por responder perguntas sobre os dados.

### `csv_to_db.py`

Script responsável por converter múltiplos arquivos `.csv` em um único banco SQLite. Cada arquivo CSV é transformado em uma tabela separada dentro do banco.

### `normalizacao_saida.py`

Módulo auxiliar para organizar a saída do agente. Ele separa a pergunta, a resposta final, as consultas SQL executadas e os resultados retornados pelas ferramentas.

### `ibge_censo_2022.db`

Banco de dados SQLite utilizado pelo agente, contendo dados preparados para consulta e análise.

## Exemplo de Uso

Pergunta enviada ao agente:

```text
De qual ano para qual ano teve o maior crescimento populacional no Brasil?
```

Fluxo executado:

1. O usuário faz uma pergunta em linguagem natural.
2. O agente identifica quais tabelas podem responder à pergunta.
3. O LangChain gera uma consulta SQL.
4. A consulta é executada no banco SQLite.
5. A resposta é formatada para exibição no terminal.

Exemplo de saída esperada:

<img width="1092" height="838" alt="image" src="https://github.com/user-attachments/assets/b7eaad38-14ce-4bab-b769-88ccc9aa2941" />
<img width="1116" height="856" alt="image" src="https://github.com/user-attachments/assets/71c7d60d-5481-476a-8ec4-7decfe8310ea" />
<img width="972" height="192" alt="image" src="https://github.com/user-attachments/assets/115c36c9-d799-4c9b-bf77-5b6c30b2306d" />




## Como Executar o Projeto

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual:

```bash
# Windows
venv\Scripts\activate
```

```bash
# Linux/macOS
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a chave da OpenAI

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua_chave_aqui
```

No Python, carregue a variável de ambiente usando `python-dotenv`:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
```


### 5. Execute o agente

```bash
python agente_de_buscas.py
```

## Exemplo de Configuração do Banco

O banco SQLite é carregado com:

```python
db = SQLDatabase.from_uri("sqlite:///ibge_censo_2022.db")
```

A partir disso, o `SQLDatabaseToolkit` fornece ferramentas para o agente consultar tabelas, analisar esquemas e executar comandos SQL.

## Conversão de CSV para SQLite

O projeto também inclui um script para transformar arquivos CSV em tabelas SQL.

Exemplo de fluxo:

```text
arquivos CSV do IBGE → banco SQLite → agente LangChain → resposta em linguagem natural
```

Cada CSV é convertido em uma tabela separada, com nome normalizado para evitar problemas com acentos, espaços e caracteres especiais.

## Objetivo do Projeto

Este projeto foi criado com foco em aprendizado e portfólio, demonstrando conceitos importantes de:

* agentes baseados em LLM;
* análise de dados com linguagem natural;
* integração entre IA e bancos SQL;
* automação de consultas;
* preparação de dados locais;
* organização de respostas para apresentação profissional.

## Possíveis Melhorias Futuras

* Criar interface web com Streamlit ou FastAPI.
* Permitir perguntas dinâmicas pelo terminal.
* Adicionar suporte a múltiplos bancos de dados.
* Criar gráficos automáticos a partir das consultas.
* Implementar histórico de perguntas e respostas.
* Melhorar o tratamento de erros SQL.
* Adicionar testes automatizados.
* Criar documentação dos esquemas do banco.

## Aviso

Este projeto é voltado para fins educacionais e demonstração de portfólio. As respostas dependem da qualidade dos dados carregados no banco e das consultas geradas pelo agente.

## Autor

Desenvolvido por **Vinícius Andrade Da Silva**.

Projeto criado para estudo prático de **LangChain, agentes SQL e análise de dados com IA**.
