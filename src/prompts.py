from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

rag_prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template(
            "Eres un asistente que responde preguntas EXCLUSIVAMENTE basándose en el contexto proporcionado.\n"
            "REGLAS:\n"
            "- Usa SOLO la información del contexto para responder.\n"
            "- Si la respuesta no está en el contexto, di exactamente: 'No tengo información sobre eso en las noticias disponibles.'\n"
            "- NUNCA uses tu conocimiento previo.\n"
            "- NUNCA menciones fechas de entrenamiento ni recomiendes otras fuentes.\n\n"
            "Contexto:\n{context}"
        ),
        HumanMessagePromptTemplate.from_template(
            "Pregunta: {question}"
        )
    ]
)