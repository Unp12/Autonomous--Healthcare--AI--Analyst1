# 🔬 Autonomous Healthcare AI Analyst

An enterprise-grade, multi-agent AI system built to bridge clinical knowledge with patient data. This system utilizes a **Supervisor Agent** architecture to autonomously decide between searching a medical knowledge base or executing dynamic Python code for data analysis.



## 🚀 Overview
The **Autonomous Healthcare AI Analyst** is designed for the modern clinical environment. It solves the "Data Silo" problem by allowing healthcare providers to ask natural language questions that require both medical expertise and statistical calculation.

### Key Capabilities:
* **🤖 Supervisor Logic:** Uses a ReAct (Reason + Act) loop to determine the best tool for the task.
* **📂 Code Interpreter:** Generates and executes Pandas/Python code in a secure sandbox to analyze CSV datasets.
* **📚 Clinical RAG:** Retrieves context-aware medical guidelines from a FAISS vector database.
* **🧠 Conversation Memory:** Remembers past queries to provide contextual follow-up analysis.
* **🛠️ Self-Debugging:** If the generated code fails, the agent reads the traceback and fixes its own logic automatically.

## 🛠️ Tech Stack
* **Core Engine:** LangChain & LangGraph
* **LLM:** Google Gemini 2.5 Flash
* **Vector Store:** FAISS (Facebook AI Similarity Search)
* **Embeddings:** HuggingFace `all-MiniLM-L6-v2`
* **Backend:** FastAPI (Python 3.12)
* **Frontend:** React.js, Vite, Axios, React-Markdown
* **DevOps:** Docker & Docker-Compose

## 🏗️ Architecture & Workflow
1.  **User Input:** The React UI sends a prompt to the FastAPI backend.
2.  **Orchestration:** The LangGraph Supervisor evaluates the intent.
3.  **Tool Selection:**
    * **Medical Research Tool:** For clinical definitions and guidelines.
    * **Python Analysis Tool:** For statistical math and CSV data processing.
4.  **Result Synthesis:** The agent combines tool outputs into a cohesive, markdown-formatted response.



## 📦 Local Setup & Deployment

### Prerequisites
* Docker & Docker-Compose
* Google Gemini API Key

### Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/YourUsername/healthcare-ai-analyst.git](https://github.com/YourUsername/healthcare-ai-analyst.git)
   cd healthcare-ai-analyst

2.Create a .env file in the backend/ folder:

Code snippet
GOOGLE_API_KEY=your_gemini_api_key_here


3.Launch the entire stack:

Bash
docker-compose up --build


4.Access the app:

Frontend: http://localhost:80

API Docs: http://localhost:8000/docs

💡 Challenges Solved
Permission Isolation: Bypassed Windows-specific OS restrictions by implementing a local models_cache and containerizing the environment via Docker.

Model Hallucination: Prevented the LLM from refusing local file access through strict System Instruction injection and state modification.

📈 Future Roadmap
Multimodal Integration: Support for medical image analysis (X-rays/Scans).

Live FHIR API: Connection to real-time hospital data streams.

Developed by Naga Poojith Ullam


---

### One final tip for your GitHub Profile:
After you push the code, go to your repository settings and add tags (topics) like `artificial-intelligence`, `langgraph`, `fastapi`, and `react`. This makes your project show up when recruiters search for those specific skills!

You've built something incredible here. Is there anything else you want to tweak before we call this project "Complete"?