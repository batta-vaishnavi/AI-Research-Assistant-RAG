# 💜 AI Research Assistant
### An Intelligent Research Paper Question-Answering System Powered by Retrieval-Augmented Generation (RAG)

## Overview

AI Research Assistant is an AI-powered document question-answering application that helps users understand research papers through natural language conversations.

Built using **Retrieval-Augmented Generation (RAG)**, the application retrieves relevant information from uploaded research papers and uses Google's Gemini API to generate context-aware, beginner-friendly answers with source references.

Instead of relying entirely on an AI model's general knowledge, the system grounds its responses in the provided research documents.

## ✨ Key Features

- **PDF Upload:** Upload new research papers directly through the application.
- **Dynamic Knowledge Base:** Automatically displays available PDF documents.
- **Document Processing:** Extracts text from PDFs and divides it into smaller chunks.
- **Semantic Search:** Uses Sentence Transformers to generate embeddings and find relevant document passages.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **AI-Powered Answers:** Uses Google's Gemini API to generate understandable explanations.
- **Source Citations:** Displays research paper filenames and page numbers.
- **Knowledge Boundary Handling:** Identifies questions that cannot be answered using the available research documents.
- **RAG vs Non-RAG Comparison:** Demonstrates the difference between document-grounded answers and general AI-generated answers.
- **Prompt Engineering:** Uses system instructions, few-shot examples, and structured prompts to improve answer quality.
- **Error Handling:** Includes input validation and retry handling for temporary Gemini API errors.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Streamlit | Interactive web application |
| Google Gemini API | AI answer generation |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment variable management |

## 🧠 How It Works

The application follows a Retrieval-Augmented Generation pipeline.

1. **Document Upload:** The user uploads a research paper in PDF format.
2. **Text Extraction:** PyPDF extracts text from the document page by page.
3. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts text chunks into numerical vector representations.
5. **Vector Storage:** ChromaDB stores the embeddings along with document metadata.
6. **Semantic Retrieval:** When a user asks a question, the system retrieves the most relevant document chunks.
7. **Answer Generation:** Gemini uses the retrieved context and engineered prompts to generate a beginner-friendly answer.
8. **Source Attribution:** The application displays the source filenames and page numbers.

### Architecture Overview

```text
       User Uploads PDF
              |
              v
       PDF Text Extraction
              |
              v
         Text Chunking
              |
              v
      Sentence Transformers
       (Embeddings)
              |
              v
           ChromaDB
              |
              |
       User Asks Question
              |
              v
       Query Embedding
              |
              v
       Semantic Retrieval
              |
              v
       Retrieved Context
              |
              v
       Gemini API + Prompts
              |
              v
       Generated Answer
              |
              v
      Answer with Sources
```

## 📚 Research Papers Included

The repository includes research papers covering topics such as:

1. Attention Is All You Need
2. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding
3. LoRA: Low-Rank Adaptation of Large Language Models
4. Retrieval-Augmented Generation research paper

Additional PDFs can be uploaded through the application.

## 📂 Project Structure

```text
rag-ai-assistant/
│
├── data/
│   ├── attention.pdf
│   ├── bert.pdf
│   ├── lora.pdf
│   ├── RAG_Research_Paper_2.pdf.pdf
│   └── Neural_Networks_2_Pages.pdf
│
├── src/
│   ├── ingest.py
│   ├── retrieve.py
│   ├── generate.py
│   └── compare.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** The local ChromaDB database is generated separately and excluded from Git using `.gitignore`.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/batta-vaishnavi/AI-Research-Assistant-RAG.git
cd AI-Research-Assistant-RAG
```

### 2. Create a Virtual Environment

```bash
py -3.12 -m venv .venv312
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\.venv312\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure the Gemini API Key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 6. Build the Knowledge Base

If you are setting up the project for the first time, ingest the included research papers:

```bash
python src/ingest.py
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🖥️ Application Sections

### 1. Research Assistant

Ask natural-language questions about the uploaded research papers and receive explanations grounded in retrieved document content.

### 2. Knowledge Base

View the available research papers and upload additional PDFs through the sidebar.

### 3. RAG vs Non-RAG Comparison

Compare two answer-generation approaches:

- **Without RAG:** Gemini generates answers using its general knowledge.
- **With RAG:** Gemini generates answers using relevant passages retrieved from the research paper database.

## 🧪 Testing and Validation

The application has been tested with:

- Self-attention mechanisms in Transformer architecture.
- BERT and Masked Language Modeling.
- Low-Rank Adaptation (LoRA).
- Neural network concepts using a newly uploaded PDF.
- Questions outside the available knowledge base.
- PDF upload and document ingestion.
- Source filename and page-number attribution.
- Empty and whitespace-only question validation.
- RAG vs Non-RAG answer comparison.

The tests demonstrated document retrieval, source attribution, and appropriate handling of questions outside the available research context.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded through `.gitignore`.
- The local ChromaDB database is not committed to the repository.

## 🚀 Future Improvements

- Deploy the application for public access.
- Improve semantic retrieval accuracy.
- Experiment with advanced retrieval and reranking techniques.
- Add support for more document formats.
- Introduce response evaluation metrics.
- Enhance conversation history and document management.

## 👩‍💻 Author

**AI/ML Project**

Developed as part of the Valentius Kryptix internship program.

---

⭐ If you find this project interesting, consider giving the repository a star!

**GitHub Repository:**  
https://github.com/batta-vaishnavi/AI-Research-Assistant-RAG
