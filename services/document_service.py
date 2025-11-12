from typing import List, Optional, Dict, Any
import os
from pathlib import Path
from llama_index import SimpleDirectoryReader, Document
from llama_index.node_parser import SimpleNodeParser

from core.config import Settings
from core.llm import LLMProvider
from core.database import PineconeManager
from utils.file_utils import FileUtils
from utils.logging_utils import LoggingUtils


class DocumentService:
    """Service for processing and managing documents in the RAG system."""

    def __init__(self, settings: Settings):
        """Initialize document service with required components."""
        self.settings = settings
        self.logger = LoggingUtils.get_logger(__name__)
        self.llm_provider = LLMProvider(settings)
        self.db = PineconeManager(settings)
        
        # Configure node parser
        self.node_parser = SimpleNodeParser.from_defaults(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP
        )

    async def process_document(self, file_path: str) -> bool:
        """Process a single document through the RAG pipeline."""
        try:
            # Validate file
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")

            # Load and parse document
            documents = SimpleDirectoryReader(input_files=[file_path]).load_data()
            
            # Split into nodes
            nodes = self.node_parser.get_nodes_from_documents(documents)
            
            # Generate embeddings
            embeddings = self.llm_provider.batch_get_embeddings(
                texts=[node.get_content() for node in nodes]
            )
            
            # Store in vector database
            vectors = [
                (node.node_id, embeddings[i], self._create_metadata(node, file_path))
                for i, node in enumerate(nodes)
            ]
            self.db.upsert_vectors(
                vectors=vectors
            )
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to process document {file_path}: {str(e)}")
            raise

    def _create_metadata(self, node, file_path: str) -> dict:
        """Create metadata dictionary for a document node."""
        return {
            "source": file_path,
            "filename": os.path.basename(file_path),
            "text": node.get_content(),
            "node_id": node.node_id,
            "document_type": Path(file_path).suffix[1:].lower()  # Remove dot
        }

    async def process_directory(self, dir_path: str) -> List[bool]:
        """Batch process all supported documents in a directory."""
        supported_extensions = ['.pdf', '.txt', '.docx', '.md']
        files = FileUtils.list_files(dir_path, extensions=supported_extensions)
        
        results = []
        for file_path in files:
            try:
                success = await self.process_document(file_path)
                results.append(success)
            except Exception:
                results.append(False)
                continue
                
        return results

    async def delete_document(self, doc_id: str) -> bool:
        """Remove a document and its chunks from the vector store."""
        try:
            # Get embeddings for the document to find its vectors
            # Note: In production, you'd want a better way to track document vectors
            query_result = self.db.query_vectors(
                query_vector=[0.0] * self.settings.EMBEDDING_DIM,
                top_k=1000,
                include_values=True,
                include_metadata=True
            )
            
            # Filter vectors belonging to this document
            vectors_to_delete = [
                match.id for match in query_result.matches 
                if match.metadata.get("source", "").endswith(doc_id)
            ]
            
            if vectors_to_delete:
                return self.db.delete_vectors(ids=vectors_to_delete)
            return False
        except Exception as e:
            self.logger.error(f"Failed to delete document {doc_id}: {str(e)}")
            raise

    async def list_documents(self) -> List[Dict[str, Any]]:
        """List all processed documents with metadata."""
        try:
            # Query with empty vector to get all documents
            result = self.db.query_vectors(
                query_vector=[0.0] * self.settings.EMBEDDING_DIM,
                top_k=1000,
                include_values=False,
                include_metadata=True
            )
            return [match.metadata for match in result.matches]
        except Exception as e:
            self.logger.error(f"Failed to list documents: {str(e)}")
            raise