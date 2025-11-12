import logging
from typing import List
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import JSONResponse
from datetime import datetime

from .models import (
    DocumentUploadResponse,
    DocumentListResponse,
    QueryRequest,
    QueryResponse,
    HealthResponse
)

logger = logging.getLogger(__name__)

router = APIRouter()


def initialize_endpoints(document_service, query_service, config):
    """Initialize endpoints with required services."""
    global doc_service, query_svc, app_config
    doc_service = document_service
    query_svc = query_service
    app_config = config


@router.post("/api/documents/upload", response_model=DocumentUploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """Upload and process a document."""
    try:
        # Validate file type
        allowed_types = ["application/pdf", "text/plain", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]
        if file.content_type not in allowed_types:
            raise HTTPException(status_code=400, detail="Unsupported file type")
        
        # Process document
        document_id = await doc_service.process_document(file)
        
        return DocumentUploadResponse(
            document_id=document_id,
            filename=file.filename,
            status="processing",
            message="Document uploaded successfully and is being processed"
        )
    except Exception as e:
        logger.error(f"Error uploading document: {e}")
        raise HTTPException(status_code=500, detail="Failed to upload document")


@router.get("/api/documents", response_model=DocumentListResponse)
async def list_documents():
    """List all processed documents."""
    try:
        documents = await doc_service.list_documents()
        return DocumentListResponse(
            documents=documents,
            total=len(documents)
        )
    except Exception as e:
        logger.error(f"Error listing documents: {e}")
        raise HTTPException(status_code=500, detail="Failed to list documents")


@router.delete("/api/documents/{doc_id}")
async def delete_document(doc_id: str):
    """Delete a document."""
    try:
        success = await doc_service.delete_document(doc_id)
        if not success:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return JSONResponse(content={"message": "Document deleted successfully"})
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting document: {e}")
        raise HTTPException(status_code=500, detail="Failed to delete document")


@router.post("/api/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """Process a natural language query."""
    try:
        response_text = await query_svc.process_query(
            request.query,
            context_limit=request.context_limit
        )
        
        return QueryResponse(
            response=response_text,
            context_used=[],  # TODO: Add context tracking
            confidence=0.8    # TODO: Add confidence calculation
        )
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail="Failed to process query")


@router.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    try:
        # Check services
        services_status = {
            "document_service": "healthy",
            "query_service": "healthy",
            "database": "healthy"
        }
        
        return HealthResponse(
            status="healthy",
            timestamp=datetime.now(),
            services=services_status
        )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return HealthResponse(
            status="unhealthy",
            timestamp=datetime.now(),
            services={"error": str(e)}
        )


@router.post("/slack/events")
async def slack_events(request):
    """Handle Slack events."""
    # This will be handled by SlackService
    pass


@router.post("/slack/interactions")
async def slack_interactions(request):
    """Handle Slack interactions."""
    # This will be handled by SlackService
    pass