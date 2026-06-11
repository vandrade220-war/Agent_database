def content_to_text(content):
    """
    Converte o conteúdo da mensagem para texto limpo.
    Funciona tanto para string quanto para listas de blocos.
    """
    if content is None:
        return ""

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        partes = []

        for item in content:
            if isinstance(item, dict):
                texto = item.get("text") or item.get("content") or ""
                partes.append(str(texto))
            else:
                partes.append(str(item))

        return "\n".join(partes).strip()

    return str(content).strip()


def get_attr_or_key(obj, attr, default=None):
    """
    Pega atributo de objeto LangChain ou chave de dict.
    """
    if isinstance(obj, dict):
        return obj.get(attr, default)

    return getattr(obj, attr, default)


def normalizar_saida_langchain(response, question=None):
    messages = response.get("messages", [])

    resposta_final = ""
    consultas_sql = []
    resultados_ferramentas = []

    for msg in messages:
        tipo = get_attr_or_key(msg, "type", "")
        role = get_attr_or_key(msg, "role", "")
        content = get_attr_or_key(msg, "content", "")

        texto = content_to_text(content)

        # Captura tool calls, onde normalmente aparece a query SQL
        tool_calls = get_attr_or_key(msg, "tool_calls", []) or []

        for tool_call in tool_calls:
            nome_tool = tool_call.get("name", "")
            args = tool_call.get("args", {})

            if isinstance(args, dict):
                query_sql = args.get("query")

                if query_sql:
                    consultas_sql.append(
                        {
                            "ferramenta": nome_tool,
                            "query": query_sql,
                        }
                    )

        # Captura respostas de ferramentas
        if tipo == "tool" or role == "tool":
            if texto:
                resultados_ferramentas.append(texto)

        # Captura a última resposta do assistente
        if tipo in ["ai", "assistant"] or role == "assistant":
            if texto:
                resposta_final = texto

    saida = {
        "pergunta": question,
        "resposta_final": resposta_final,
        "consultas_sql": consultas_sql,
        "resultados_ferramentas": resultados_ferramentas,
    }

    return saida

def imprimir_saida_portfolio(saida):
    print("\n" + "=" * 80)
    print("CONSULTA COM LANGCHAIN SQL AGENT")
    print("=" * 80)

    print("\nPERGUNTA:")
    print(saida["pergunta"])

    if saida["consultas_sql"]:
        print("\nSQL EXECUTADO:")

        for i, item in enumerate(saida["consultas_sql"], start=1):
            print(f"\nConsulta {i}:")
            print(f"Ferramenta: {item['ferramenta']}")
            print(item["query"])

    if saida["resultados_ferramentas"]:
        print("\nRESULTADOS DAS FERRAMENTAS:")

        for i, resultado in enumerate(saida["resultados_ferramentas"], start=1):
            print(f"\nResultado {i}:")
            print(resultado)
    
    print("\nRESPOSTA FINAL:")
    print(saida["resposta_final"])

    print("\n" + "=" * 80)