# RAG Service Architecture Design

## Overview
A simple yet powerful Retrieval-Augmented Generation (RAG) service built with FastAPI, LlamaIndex, and Slack integration. This service allows users to upload documents and chat with their data through Slack.

## Architecture Components

### 1. Core Components
- **FastAPI Backend**: RESTful API for document management and query processing
- **LlamaIndex**: Document processing, embedding generation, and retrieval
- **Vector Database**: Pinecone for production-scale vector storage and similarity search
- **Slack Integration**: Real-time chat interface for user interaction

### 2. Data Flow
1. **Document Upload** → FastAPI endpoint accepts files
2. **Document Processing** → LlamaIndex extracts text and generates embeddings
3. **Vector Storage** → Embeddings stored in ChromaDB
4. **Query Processing** → User queries processed through RAG pipeline
5. **Response Generation** → LLM generates context-aware responses
6. **Slack Delivery** → Responses sent back to Slack channel

## Technology Stack

### Backend
- **FastAPI**: High-performance web framework with automatic OpenAPI docs
- **Uvicorn**: ASGI server for running FastAPI
- **LlamaIndex**: Document processing and retrieval framework
- **Pinecone**: Production-grade vector database for embeddings
- **OpenAI API**: Primary LLM for response generation and embeddings

### Integration
- **Slack Bolt**: Official Slack SDK for bot integration
- **Python-dotenv**: Environment variable management

### Deployment
- **Docker**: Containerization for consistent environments
- **Docker Compose**: Multi-container orchestration
- **Python 3.10+**: Modern Python version with async support

## Project Structure
```
company-knowledge-RAG/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── api/
│   │   ├── endpoints.py     # API endpoints (upload, query, health)
│   │   └── models.py       # Pydantic models for request/response
│   ├── core/
│   │   ├── config.py        # Application configuration
│   │   ├── database.py      # Pinecone connection and management
│   │   └── llm.py          # LLM provider setup and management
│   ├── services/
│   │   ├── document_service.py  # Document processing with LlamaIndex
│   │   ├── query_service.py     # Query processing and RAG
│   │   └── slack_service.py     # Slack bot integration
│   └── utils/
│       ├── file_utils.py    # File handling utilities
│       └── logging_utils.py # Logging configuration
├── data/
│   └── documents/           # Uploaded document storage
├── tests/                  # Test suite
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container configuration
├── docker-compose.yml      # Multi-service deployment
├── .env.example           # Environment variables template
└── README.md              # Project documentation
```

## API Endpoints

### Document Management
- `POST /api/documents/upload` - Upload documents (PDF, TXT, DOCX)
- `GET /api/documents` - List all processed documents
- `DELETE /api/documents/{doc_id}` - Remove a document

### Query Endpoints
- `POST /api/query` - Process natural language queries
- `GET /api/health` - Service health check

### Slack Webhooks
- `POST /slack/events` - Slack event handler
- `POST /slack/interactions` - Slack interaction handler

## Implementation Details

### Document Processing Pipeline
1. **File Upload**: FastAPI receives multipart form data
2. **Text Extraction**: LlamaIndex readers parse different file formats
3. **Chunking**: Documents split into manageable chunks (512-1024 tokens)
4. **Embedding Generation**: OpenAI embeddings created for each chunk
5. **Vector Storage**: Embeddings stored in Pinecone with metadata

### Query Processing Pipeline
1. **Query Reception**: User query received via Slack or API
2. **Embedding Generation**: Query converted to embedding vector
3. **Similarity Search**: Top-k most relevant document chunks retrieved
4. **Context Augmentation**: Retrieved context combined with query
5. **LLM Generation**: Enhanced prompt sent to LLM for response
6. **Response Delivery**: Formatted response sent back to user

### Slack Integration
- **Slack App Configuration**: OAuth permissions for bot functionality
- **Event Subscription**: Message events for direct mentions and DMs
- **Slash Commands**: `/ask` command for quick queries
- **Interactive Components**: Buttons for document management

## Security Considerations

### API Security
- **CORS Configuration**: Restricted to trusted origins
- **Rate Limiting**: Prevent abuse of API endpoints
- **Authentication**: Optional API key authentication for production

### Data Security
- **File Validation**: Check file types and sizes
- **Environment Variables**: Secrets management via .env
- **Vector Database**: Pinecone managed service with secure API access

## Scaling Considerations

### Horizontal Scaling
- **Stateless API**: FastAPI workers can be scaled horizontally
- **Vector Database**: Pinecone automatically scales with usage
- **Caching**: Redis for frequent query results caching

### Performance Optimization
- **Async Processing**: Background tasks for document ingestion
- **Batch Processing**: Process multiple documents concurrently
- **Embedding Cache**: Cache common embeddings to reduce API calls

## Deployment Options

### Development
```bash
# Local development with hot reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production with Docker
```bash
# Build and run with Docker Compose
docker-compose up --build
```

### Cloud Deployment
- **AWS**: ECS/EKS with Fargate
- **GCP**: Cloud Run or GKE
- **Azure**: Container Apps or AKS

## Environment Variables
```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key

# Slack Configuration
SLACK_BOT_TOKEN=xoxb-your-bot-token
SLACK_SIGNING_SECRET=your-signing-secret

# Application Settings
ENVIRONMENT=development
LOG_LEVEL=INFO
MAX_FILE_SIZE=10485760  # 10MB

# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=your_pinecone_environment
PINECONE_INDEX_NAME=company-knowledge-rag
```