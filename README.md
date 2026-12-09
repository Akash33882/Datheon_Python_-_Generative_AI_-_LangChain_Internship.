# Datheon Internship Projects

**Python • Generative AI • LangChain • RAG • AI Agents • Streamlit**

A collection of four hands-on projects developed during my **Python and Generative AI internship training at Datheon**. These assignments helped me explore structured LLM outputs, document-grounded question answering, autonomous tool-calling agents, and interactive AI applications.

> **Note:** These are learning and demonstration projects, not production-ready services. Some components were developed with AI assistance and tested/debugged as part of my learning process.

## Projects at a Glance

| Task | Project | Main technologies | What it demonstrates |
| --- | --- | --- | --- |
| **01** | Structured LLM Prompt Pipeline & JSON Extractor | Python, Gemini API, JSON, Pydantic | Extracting structured fields from unstructured text using prompts and validation |
| **02** | Document Q&A Assistant with RAG & Vector Embeddings | Python, LangChain, Google embeddings, ChromaDB, Gemini | Retrieving relevant PDF passages and answering questions with source references |
| **03** | Multi-Tool Autonomous AI Agent | Python, LangChain, Gemini, DDGS | Selecting and executing calculator, web search, and local file-reader tools |
| **04** | Interactive Full-Stack AI Chatbot with Streamlit | Python, Streamlit, Gemini, LangChain, ChromaDB, PyPDF | Browser-based PDF question answering with chat history and source references |

## Task 1 — Structured LLM Prompt Pipeline & JSON Extractor

**Goal:** Convert unstructured content, such as invoice or résumé text, into organized machine-readable output.

**Covered concepts:**
- Reusable prompts and LLM integration with Google Gemini.
- Extraction of specified fields from input text.
- JSON output and schema-oriented validation using Pydantic.
- Handling fields that are missing from the input.

**Learning focus:** Prompt design, structured output, data extraction, and validation.

## Task 2 — Document Q&A Assistant with RAG & Vector Embeddings

**Goal:** Answer questions using information retrieved from a supplied PDF, rather than relying only on an LLM's general knowledge.

**Pipeline:**

```text
PDF document
    ↓
Load and extract text
    ↓
Split into overlapping chunks
    ↓
Generate embeddings
    ↓
Store and search in ChromaDB
    ↓
Retrieve relevant passages
    ↓
Gemini generates an answer with source references
```

**Implemented and tested:**
- PDF loading and metadata extraction.
- Recursive text chunking.
- Embeddings through a Google Gemini embedding model.
- Persistent ChromaDB vector storage.
- Similarity search and retrieval-grounded answers.
- Source references in the returned answers.

**Example question:** `Summarize the main ideas in my study notes.`

## Task 3 — Multi-Tool Autonomous AI Agent

**Goal:** Build an agent that decides which tools to call based on a user's natural-language request.

**Tools:**

| Tool | Purpose |
| --- | --- |
| `calculator` | Performs addition, subtraction, multiplication, and division |
| `web_search` | Retrieves web search results and URLs using DDGS |
| `read_local_file` | Reads approved `.txt` and `.md` documents from a restricted folder |

**Implemented and tested:**
- Gemini tool calling through LangChain's `create_agent()`.
- Multi-step and multi-tool requests.
- Interactive command-line chat with conversation history.
- Tool call logs showing names, arguments, and responses.
- `clear` and `exit` commands.
- File-path restrictions, file-type checks, and basic API error handling.

**Example request:**

> Read `python_notes.txt`, count the numbered topics, multiply the count by 10, then find the official Python documentation website.

In testing, the agent used the file reader, calculator, and web search tools to complete this task.

## Task 4 — Interactive Full-Stack AI Chatbot with Streamlit

**Goal:** Turn document Q&A into a usable browser-based chatbot.

**Features developed:**
- Streamlit chat interface and session-based message history.
- PDF upload and text extraction.
- Chunking, embeddings, and ChromaDB-backed document retrieval.
- Gemini-generated answers based on retrieved document context.
- Source references and a source-details section.
- Follow-up questions using recent conversation context.
- Clear Chat and switching between uploaded documents.

**Example request:** `Upload a PDF and ask: "What are the key topics covered in this document?"`

> API limits, model availability, and file size can affect uploads and responses. Source references should be checked against the original document. Streaming-response integration is not claimed as verified here.

## Technologies Used

| Area | Tools |
| --- | --- |
| Language | Python |
| Generative AI | Google Gemini API |
| Agent and RAG framework | LangChain |
| Vector storage | ChromaDB |
| Embeddings | Google Generative AI embeddings |
| Web search | DDGS |
| Application UI | Streamlit |
| PDF processing | LangChain PDF loader, PyPDF |
| Data validation | Pydantic |
| Configuration | python-dotenv |
| Development | VS Code, Git, GitHub |

## Repository Layout

The folders for each task are separate. Their exact names may differ slightly in this repository.

```text
Datheon-Intership-Projects/
│
├── Task 1 ... /
├── Task 2 ... /
├── Task 3 Multi-Tool Autonomous AI Agent/
├── Task 4 Interactive Full-Stack AI Chatbot with Streamlit/
└── README.md                ← This file
```

Each task has its own Python scripts, dependencies, and setup requirements. Check the task's folder for more specific documentation.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Akash33882/Datheon-Intership-Projects.git
```

### 2. Open the project you want to run

Navigate into the relevant task folder. Run the following commands **from that folder**, not from the repository root.

### 3. Create and activate a virtual environment (Windows, Python 3.12)

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\Activate.ps1
```

### 4. Install dependencies

If that task includes `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure Gemini

If the task requires Gemini, create a local `.env` file using its `.env.example` as a guide. For example:

```dotenv
GEMINI_API_KEY=YOUR_API_KEY_HERE
GEMINI_CHAT_MODEL=YOUR_AVAILABLE_CHAT_MODEL
```

Use a model supported by your Gemini API project. Some tasks also need additional settings such as `CHROMA_DB_PATH`.

### 6. Start an application

For **Task 3**:

```powershell
python interactive_agent.py
```

For **Task 4**:

```powershell
python -m streamlit run app.py
```

Tasks 1 and 2 use their own scripts; refer to their respective folders for the relevant entry points and instructions. Task 4 may optionally connect to Task 2's persisted ChromaDB, depending on its local configuration.

## Safety and Limitations

- **Never commit `.env` files or real API keys.** Use `.env.example` with placeholders instead.
- Local files read by the agent and PDF content submitted to the chatbot may be sent to Gemini for processing. Do not use confidential documents without appropriate permission.
- Web search results and document contents are untrusted data; generated answers may be incomplete or incorrect.
- Gemini requests depend on model availability, usage limits, and an internet connection.
- Local vector databases and virtual environments should usually stay outside version control.
- These applications are educational prototypes; security, reliability, and performance would need further work for production use.

## What I Learned

Across the four tasks, I gained practical experience with:

1. Designing prompts that produce structured LLM responses.
2. Processing documents into chunks and vector embeddings.
3. Building retrieval-augmented question-answering systems.
4. Creating LangChain agents that choose and execute external tools.
5. Managing interactive conversations and session state.
6. Debugging dependency issues, API errors, retrieval problems, and integration challenges.
7. Organizing, documenting, and sharing multi-project Python work.

## Author

**Akash CN**  
B.E. Artificial Intelligence & Data Science  
Mysuru, Karnataka, India

- **GitHub:** [Akash33882](https://github.com/Akash33882)
- **LinkedIn:** [akash-cn-a11289330](https://www.linkedin.com/in/akash-cn-a11289330)

---

*Developed as part of Datheon internship training. Feedback and suggestions for improvement are welcome.*
