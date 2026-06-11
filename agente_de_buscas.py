import os


from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit

from normalizacao_saida import normalizar_saida_langchain, imprimir_saida_portfolio


os.environ["OPENAI_API_KEY"] = "Sua_chave_aqui"

model = ChatOpenAI(
    model='gpt-5.4-mini',
    use_responses_api=True,)

db = SQLDatabase.from_uri("sqlite:///ibge_censo_2022.db")

toolkit = SQLDatabaseToolkit(
    db=db, 
    llm=model
)

system_prompt = """
Você é um assistente de análise de dados. 
Você tem acesso a um banco de dados SQL com informações do censo brasileiro de 2022. 
Use as ferramentas disponíveis para responder às perguntas dos usuários sobre os dados do censo.
"""

agent = create_agent(  
    model=model,
    tools=toolkit.get_tools(),
    system_prompt=system_prompt,
    debug=True,
)

question = "De qual ano para qual ano que teve o maior crescimento populacional no Brasil?"

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": question,
            }
        ]
    },
    stream_mode="values"
)

saida = normalizar_saida_langchain(response, question)

imprimir_saida_portfolio(saida)