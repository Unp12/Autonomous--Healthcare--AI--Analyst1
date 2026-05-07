import os
os.environ['HF_HOME'] = './models_cache'

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.tools import PythonAstREPLTool
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

# Load API keys immediately
load_dotenv()

@tool
def medical_research_tool(query: str) -> str:
    """Use this tool ONLY to search the medical knowledge base for clinical guidelines, definitions, and disease information."""
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    try:
        vectorstore = FAISS.load_local("faiss_medical_index", embeddings, allow_dangerous_deserialization=True)
        docs = vectorstore.similarity_search(query, k=1)
        return docs[0].page_content
    except Exception as e:
        return f"Error accessing medical database: {e}"

# This is the new function FastAPI will call to wake up the AI
def get_ai_agent():
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    data_analyst_tool = PythonAstREPLTool()
    tools = [data_analyst_tool, medical_research_tool]
    
    # Back to basics - no modifier arguments!
    return create_react_agent(llm, tools)