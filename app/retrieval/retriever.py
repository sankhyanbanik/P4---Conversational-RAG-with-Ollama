# app/retrieval/retriever.py

from app.vectorstore.vectordb import get_vectorstore
from app.core.config import settings
from app.core.logging import logger


def get_retriever():
    """
    Create a retriever from vector store
    """

    logger.info("Initializing retriever...")

    vectordb = get_vectorstore()

    retriever = vectordb.as_retriever(
        search_kwargs={"k": settings.TOP_K}
    )

    return retriever


def retrieve_documents(query: str):
    """
    Retrieve relevant documents for a query
    """

    if not query:
        logger.warning("Empty query received.")
        return []

    retriever = get_retriever()

    logger.info(f"Retrieving documents for query: {query}")

    docs = retriever.invoke(query)

    logger.info(f"Retrieved {len(docs)} documents")

    return docs