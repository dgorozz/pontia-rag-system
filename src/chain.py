from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from src.prompts import rag_prompt
from src.services.vector_store import vector_db
from src.services.llm import llm


async def get_source(input_dict):
    question = input_dict["question"]
    docs = await vector_db.asimilarity_search(
        query=f"search_query: {question}", # https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
        k=3
    )
    return docs

def format_docs(input_dict):
    context = "\n\n".join(doc.page_content.replace("search_document: ", "") for doc in input_dict["docs"])
    return context

def format_urls(input_dict):
    return [doc.metadata.get("url") for doc in input_dict["docs"]]


answer_generation_chain = rag_prompt | llm | StrOutputParser()


rag_chain = (
    RunnablePassthrough.assign(
        docs=RunnableLambda(func=lambda x: None, afunc=get_source)
    ).assign(
        urls=RunnableLambda(format_urls)
    ).assign(
        context=RunnableLambda(format_docs)
    ).assign(
        answer=answer_generation_chain
    )
)