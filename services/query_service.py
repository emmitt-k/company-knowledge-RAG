import logging
from typing import List, Optional

from core.llm import LLMProvider
from core.database import PineconeManager
from llama_index.schema import Document

from utils.logging_utils import LoggingUtils

logger = LoggingUtils.get_logger(__name__)

class QueryService:
    """
    Service for processing queries using RAG pipeline
    """

    def __init__(self, llm_provider: LLMProvider, db: PineconeManager):
        self.llm_provider = llm_provider
        self.db = db

    async def process_query(self, query: str, top_k: int = 5) -> str:
        """
        Process a natural language query using RAG pipeline

        Args:
            query: The user query string
            top_k: Number of relevant chunks to retrieve

        Returns:
            Generated response combining retrieved context and LLM generation
        """
        logger.info(f"Processing query: {query}")
        try:
            # Generate query embedding
            query_embedding = self.llm_provider.batch_get_embeddings([query])
            
            # Retrieve relevant chunks
            results = self.db.query_vectors(
                query_vector=query_embedding[0] if query_embedding else [0.0] * 1536,  # Default embedding dimension
                top_k=top_k,
                include_values=True,
                include_metadata=True
            )
            
            # Build context from retrieved chunks
            context = "\n\n".join([
                f"Document {i+1}: {match.metadata.get('text', '')}"
                for i, match in enumerate(results.matches)
            ])
            
            # Generate response using LLM
            prompt = f"""Use the following context to answer the question at the end.
            Context:
            {context}

            Question: {query}
            Answer:"""
            
            messages = [
                {"role": "system", "content": "You are a helpful assistant that answers questions based on provided context."},
                {"role": "user", "content": prompt}
            ]
            response = self.llm_provider.get_chat_completion(messages)
            logger.info(f"Query processed successfully")
            return response or ""  # Ensure we always return a string
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            raise

    # TODO: Implement cache system for frequent queries