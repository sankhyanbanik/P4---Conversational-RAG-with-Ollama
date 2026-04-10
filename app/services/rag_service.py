# app/services/rag_service.py

from app.chains.rag_langchain import LangChainRAG
from app.chains.conversational_chain import ConversationalRAG

from app.services.citation_service import extract_citations, format_citations

from app.core.logging import logger


class RAGService:
    """
    Service layer for RAG operations
    """

    def __init__(self):
        self.rag_chain = LangChainRAG()
        self.chat_chain = ConversationalRAG()

    def query(self, question: str) -> dict:
        """
        Single-turn RAG query
        """

        logger.info(f"Processing query: {question}")

        try:
            result = self.rag_chain.run(question)

            # 🔥 NEW: extract & format citations
            citations = extract_citations(result["sources"])
            formatted_sources = format_citations(citations)

            return {
                "answer": result["answer"],
                "sources": formatted_sources
            }

        except Exception as e:
            logger.error(f"Error in query: {e}")
            return {
                "answer": "Something went wrong.",
                "sources": []
            }

    def chat(self, question: str) -> dict:
        """
        Conversational RAG query
        """

        logger.info(f"Processing chat query: {question}")

        try:
            result = self.chat_chain.run(question)

            # 🔥 NEW: extract & format citations
            citations = extract_citations(result["sources"])
            formatted_sources = format_citations(citations)

            return {
                "answer": result["answer"],
                "sources": formatted_sources
            }

        except Exception as e:
            logger.error(f"Error in chat: {e}")
            return {
                "answer": "Something went wrong.",
                "sources": []
            }

    def clear_chat(self):
        """
        Clear conversation memory
        """

        logger.info("Clearing chat memory...")

        self.chat_chain.clear_memory()