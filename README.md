
# Smart PDF Assist -Build based on RAG 

##  Project Overview

SmartPDF Assist is a Generative AI application that uses Retrieval-Augmented Generation (RAG) to answer user questions based on multiple PDF documents.

The application retrieves relevant information from documents and generates simple, context-based answers using a Large Language Model (LLM).

##  Features

- Multiple PDF document loading
- Intelligent document processing
- Automatic text chunking
- Hugging Face text embeddings
- ChromaDB vector storage
- Semantic similarity search
- Context-based answer generation
- Beginner-friendly explanations
- Interactive command-line interface

##  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | RAG pipeline development |
| Groq | LLM inference |
| open ai Model | Answer generation |
| Hugging Face | Text embeddings |
| ChromaDB | Vector database |
| PyPDFLoader | PDF document loading |
| Python-dotenv | Environment variable management |

 RAG Architecture

```text
Multiple PDF Documents
         ↓
    Document Loader
         ↓
     Text Splitter
         ↓
 Hugging Face Embeddings
         ↓
  Chroma Vector Database
         ↓
     User Question
         ↓
   Similarity Search
         ↓
   Retrieved Context
         ↓
    Prompt Template
         ↓
      Groq LLM
         ↓
    Generated Answer
```

##  RAG Configuration

| Parameter | Value |
|---|---|
| LLM | openai/gpt-oss-20b |
| Embedding Model | all-MiniLM-L6-v2 |
| Chunk Size | 600 |
| Chunk Overlap | 60 |
| Retrieved Chunks | 2 |
| Search Type | Similarity |
| Maximum Output Tokens | 1000 |



##  Sample Usage

Example interaction:

```text
Enter the Question: What is swram intelligence?
```

The application retrieves relevant information from the uploaded study documents and generates an explanation based on the retrieved context.


##  Concepts Implemented

- Generative AI
- Large Language Models
- Retrieval-Augmented Generation
- Prompt Engineering
- Semantic Search
- Vector Databases
- Text Embeddings
- LangChain Expression Language
- Document Processing
- Output Parsing

##  Future Enhancements

- Streamlit-based user interface
- Dynamic PDF uploading
- Conversational memory
- Source citations
- Persistent vector database
- Graph RAG integration
- Multilingual support

##  Author

**Patnala Meher Sai Abhiram**


## ⭐ Support

If you find this project useful, consider giving the repository a star on GitHub.
