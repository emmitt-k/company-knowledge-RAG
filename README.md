# Company Knowledge RAG

A powerful Retrieval-Augmented Generation (RAG) service that allows teams to upload documents and chat with their data through Slack. Built with FastAPI, LlamaIndex, and Pinecone for production-scale document intelligence.

## 🚀 Features

- **Document Intelligence**: Upload PDFs, Word docs, and text files
- **Natural Language Queries**: Ask questions about your documents in plain English
- **Slack Integration**: Chat with your documents directly in Slack
- **Vector Search**: Pinecone-powered semantic search for accurate results
- **Real-time Processing**: Fast document ingestion and query response
- **Production Ready**: Dockerized deployment with proper error handling

## 🏗️ Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Slack     │    │   FastAPI   │    │  Pinecone   │
│  Interface  │◄──►│   Backend   │◄──►│   Vector    │
│             │    │             │    │  Database   │
└─────────────┘    └─────────────┘    └─────────────┘
                        │
                        ▼
                 ┌─────────────┐
                 │ LlamaIndex  │
                 │  & OpenAI   │
                 └─────────────┘
```

## 📋 Prerequisites

- Python 3.10+
- OpenAI API Key
- Pinecone API Key
- Slack Bot Token (optional)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd company-knowledge-RAG
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Run the application**
   ```bash
   # Development
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   
   # Production with Docker
   docker-compose up --build
   ```

## 🔧 Configuration

Set these environment variables in your `.env` file:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key

# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=your_pinecone_environment
PINECONE_INDEX_NAME=company-knowledge-rag

# Slack Configuration (optional)
SLACK_BOT_TOKEN=xoxb-your-bot-token
SLACK_SIGNING_SECRET=your-signing-secret

# Application Settings
ENVIRONMENT=development
LOG_LEVEL=INFO
MAX_FILE_SIZE=10485760  # 10MB
```

## 📡 API Endpoints

### Document Management
- `POST /api/documents/upload` - Upload documents (PDF, DOCX, TXT)
- `GET /api/documents` - List all processed documents
- `DELETE /api/documents/{doc_id}` - Remove a document

### Query Processing
- `POST /api/query` - Process natural language queries
- `GET /api/health` - Service health check

### Slack Integration
- `POST /slack/events` - Slack event handler
- `POST /slack/interactions` - Slack interaction handler

## 💬 Slack Usage

Once configured, you can interact with your documents in Slack:

1. **Direct Mention**: `@YourBotName What does our employee handbook say about vacation?`
2. **Slash Command**: `/ask What are the company policies?`

## 🚀 Deployment

### Development
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production with Docker
```bash
docker-compose up --build
```

### Cloud Deployment
- **AWS**: ECS/EKS with Fargate
- **GCP**: Cloud Run or GKE
- **Azure**: Container Apps or AKS

## 🧪 Testing

```bash
# Run tests
pytest tests/

# Test document upload
curl -X POST "http://localhost:8000/api/documents/upload" \
  -F "file=@your-document.pdf"

# Test query
curl -X POST "http://localhost:8000/api/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the company policies?"}'
```

## 📁 Project Structure

```
company-knowledge-RAG/
├── api/                    # FastAPI endpoints and models
├── core/                   # Core services (config, database, LLM)
├── services/               # Business logic services
├── utils/                  # Utility functions
├── requirements.txt        # Python dependencies
├── docker-compose.yml      # Docker orchestration
└── README.md              # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For issues and questions:
1. Check the documentation
2. Search existing issues
3. Create a new issue with detailed information

## 🔮 Roadmap

- [ ] Multi-language support
- [ ] Advanced document chunking strategies
- [ ] User authentication and access control
- [ ] Document version management
- [ ] Advanced query analytics
- [ ] Integration with more file types
- [ ] Web interface for document management