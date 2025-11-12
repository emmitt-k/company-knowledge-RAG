from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class DocumentUploadResponse(BaseModel):
    """Response model for document upload endpoint."""
    document_id: str = Field(..., description="Unique identifier for the uploaded document")
    filename: str = Field(..., description="Original filename")
    status: str = Field(..., description="Processing status")
    message: str = Field(..., description="Status message")


class DocumentListResponse(BaseModel):
    """Response model for listing documents."""
    documents: List[dict] = Field(..., description="List of document metadata")
    total: int = Field(..., description="Total number of documents")


class QueryRequest(BaseModel):
    """Request model for query endpoint."""
    query: str = Field(..., description="Natural language query")
    context_limit: int = Field(default=5, description="Number of context chunks to retrieve")


class QueryResponse(BaseModel):
    """Response model for query endpoint."""
    response: str = Field(..., description="Generated response")
    context_used: List[str] = Field(..., description="Context chunks used for generation")
    confidence: float = Field(..., description="Confidence score for the response")


class HealthResponse(BaseModel):
    """Response model for health check endpoint."""
    status: str = Field(..., description="Service health status")
    timestamp: datetime = Field(..., description="Health check timestamp")
    services: dict = Field(..., description="Status of individual services")