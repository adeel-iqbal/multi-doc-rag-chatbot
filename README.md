# 🧠 OmniRAG - Multi-Document RAG Chatbot

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-green.svg)](https://langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange.svg)](https://openai.com/)
[![Chainlit](https://img.shields.io/badge/Chainlit-UI-purple.svg)](https://chainlit.io/)

> **Intelligent multi-document chatbot for professionals and researchers.** Query across multiple documents simultaneously with GPT-4 powered RAG, persistent ChromaDB storage, and conversational UI.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Screenshots](#-screenshots)
- [How It Works](#-how-it-works)
- [API Keys Required](#-api-keys-required)
- [License](#-license)
- [Contact](#-contact)

---

## 🎯 Overview

**OmniRAG** is a powerful Retrieval-Augmented Generation (RAG) chatbot that allows users to upload multiple documents and interact with them through natural language queries. Built with LangChain and powered by OpenAI's GPT-4, it provides intelligent, context-aware responses by retrieving relevant information from your uploaded documents.

Whether you're a researcher analyzing papers, a professional reviewing reports, or a student studying materials, OmniRAG makes document comprehension effortless.

---

## ✨ Features

- **🗂️ Multi-Document Support**: Upload and query up to 20 documents simultaneously
- **📄 Multiple File Formats**: Supports PDF, DOCX, and TXT files (max 500MB total)
- **🧠 Conversational Memory**: Maintains chat history for contextual follow-up questions
- **💾 Persistent Vector Storage**: ChromaDB ensures crash-proof document indexing
- **🔍 Smart Retrieval**: Context-aware question reformulation for better accuracy
- **⚡ Real-time Processing**: Live progress updates during document ingestion
- **🎨 Modern UI**: Clean, professional interface built with Chainlit
- **🔒 Session Isolation**: Each session uses unique vector store for data privacy

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Core programming language |
| **LangChain** | RAG orchestration and chain management |
| **OpenAI GPT-4** | Language model for response generation |
| **ChromaDB** | Vector database for document embeddings |
| **Chainlit** | Interactive web UI framework |
| **PyPDF** | PDF document parsing |
| **Docx2txt** | Word document processing |

---

## 📁 Project Structure

```
multi-doc-rag-chatbot/
│
├── app.py                      # Main Chainlit application
├── backend/
│   ├── rag.py                  # RAG chain and vectorstore logic
│   └── loaders.py              # Document loaders for different formats
│
├── .chainlit/
│   ├── config.toml             # Chainlit configuration
│   └── translations/           # UI translations
│
├── chainlit.md                 # Welcome page markdown
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (not in repo)
├── .gitignore                  # Git ignore rules
├── README.md                   # This file
│
└── screenshots/                # Application preview images
    ├── preview1.png
    ├── preview2.png
    └── preview3.png
```

---

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- OpenAI API key
- Git

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/multi-doc-rag-chatbot.git
   cd multi-doc-rag-chatbot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Run the application**
   ```bash
   chainlit run app.py -w
   ```

6. **Access the application**
   
   Open your browser and navigate to `http://localhost:8000`

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following:

```env
OPENAI_API_KEY=sk-...your_key_here
```

### Chainlit Configuration

Key settings in `.chainlit/config.toml`:

```toml
[UI]
name = "OmniRAG"
default_theme = "dark"
layout = "wide"

[features.spontaneous_file_upload]
enabled = true
accept = ["*/*"]
max_files = 20
max_size_mb = 500
```

### Customization Options

- **Chunk Size**: Modify `chunk_size` in `rag.py` (default: 1000)
- **Temperature**: Adjust LLM temperature in `rag.py` (default: 0.7)
- **Session Timeout**: Change in `config.toml` (default: 2 hours)
- **Max Files**: Modify in `app.py` (default: 20 files)

---

## 💻 Usage

### Basic Workflow

1. **Launch the Application**
   ```bash
   chainlit run app.py -w
   ```

2. **Upload Documents**
   - Click the upload prompt when starting
   - Select multiple files (PDF, DOCX, or TXT)
   - Wait for processing to complete

3. **Ask Questions**
   - Type your question in the chat input
   - Get AI-powered answers based on your documents
   - Ask follow-up questions with full context retention

4. **Upload More Documents**
   - Use the paperclip icon to add more files anytime
   - New documents are added to the existing knowledge base

### Example Questions

- "Summarize the main points from all documents"
- "What are the key differences between document A and document B?"
- "Find all mentions of [specific topic] across the documents"
- "Explain the methodology described in section 3"

---

## 📸 Screenshots

### Upload Interface
![Chat Interface](screenshots/preview1.png)

### Chat Interface
![Upload Interface](screenshots/preview2.png)

### Multi-Document Query
![Multi-Document Query](screenshots/preview3.png)

---

## 🔄 How It Works

### Architecture Overview

```
User Upload → Document Loaders → Text Splitting → 
Embeddings (OpenAI) → ChromaDB Storage → 
Query → Retrieval → GPT-4 Response → User
```

### RAG Pipeline

1. **Document Ingestion**
   - Files are loaded using format-specific loaders
   - Text is split into chunks (1000 chars, 200 overlap)
   - Embeddings are generated using `text-embedding-ada-002`

2. **Vector Storage**
   - ChromaDB stores embeddings with persistent storage
   - Each session gets a unique UUID-based collection

3. **Query Processing**
   - User questions are contextualized with chat history
   - Relevant chunks are retrieved from ChromaDB
   - GPT-4 generates comprehensive answers

4. **Response Generation**
   - Combines retrieved context with conversation history
   - Produces professional, structured responses
   - Maintains context for follow-up questions

---

## 🔑 API Keys Required

This project requires the following API keys:

1. **OpenAI API Key** (Required)
   - Get it from: https://platform.openai.com/api-keys
   - Used for: GPT-4 responses and text embeddings
   - Add to `.env` as `OPENAI_API_KEY`

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

**Adeel Iqbal Memon**

- Email: [adeelmemon096@yahoo.com](mailto:adeelmemon096@yahoo.com)
- LinkedIn: [linkedin.com/in/adeeliqbalmemon](https://linkedin.com/in/adeeliqbalmemon)
- GitHub: [adeel-iqbal](https://github.com/adeel-iqbal/multi-doc-rag-chatbot)

---

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) for RAG orchestration
- UI powered by [Chainlit](https://chainlit.io/)
- Vector storage by [ChromaDB](https://www.trychroma.com/)
- AI capabilities by [OpenAI](https://openai.com/)

---

## ⭐ Star This Repository

If you find this project helpful, please consider giving it a star! It helps others discover the project and motivates further development.

---

<div align="center">

**Made with ❤️ by Adeel Iqbal Memon**

*Turning documents into conversations, one query at a time.*

</div>
