from typing import Optional
import pinecone
from .config import settings

class PineconeManager:
    def __init__(self):
        self.index = None

    def initialize(self):
        """Initialize Pinecone connection and get index"""
        pinecone.init(
            api_key=settings.pinecone_api_key,
            environment=settings.pinecone_environment
        )
        self.index = pinecone.Index(settings.pinecone_index_name)

    def upsert_vectors(self, vectors: list[tuple], namespace: Optional[str] = None):
        """Upsert vectors to Pinecone index"""
        return self.index.upsert(
            vectors=vectors,
            namespace=namespace
        )

    def query_vectors(self, query_vector: list[float], namespace: Optional[str] = None, top_k: int = 5, include_values: bool = True, include_metadata: bool = True):
        """Query similar vectors from Pinecone index
        
        Args:
            query_vector: The vector to query against
            namespace: Optional namespace for the query
            top_k: Number of results to return
            include_values: Whether to include vector values in results
            include_metadata: Whether to include metadata in results
        """
        return self.index.query(
            vector=query_vector,
            namespace=namespace,
            top_k=top_k,
            include_values=include_values,
            include_metadata=include_metadata
        )

    def delete_vectors(self, ids: list[str], namespace: Optional[str] = None):
        """Delete vectors from Pinecone index"""
        return self.index.delete(
            ids=ids,
            namespace=namespace
        )

    def __del__(self):
        """Clean up resources"""
        if hasattr(self, 'index') and self.index:
            pinecone.deinit()