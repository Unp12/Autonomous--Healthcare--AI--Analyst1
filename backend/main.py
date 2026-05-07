from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
from graph import get_ai_agent

# 1. Initialize Server
app = FastAPI(title="Nexus AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = get_ai_agent()

# 2. UPGRADE: Accept an array of message history
class ChatRequest(BaseModel):
    messages: List[Dict[str, str]]

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        system_instruction = """You are an elite Autonomous Healthcare AI. 
        You have a local Python sandbox tool. 
        Whenever a user asks you to read a CSV, analyze data, or do math, YOU MUST USE THE PYTHON TOOL to write and execute pandas code. 
        Never say you cannot read local files."""

        # 3. UPGRADE: Build the conversation block starting with the system prompt
        formatted_messages = [("system", system_instruction)]
        
        # Loop through the React history and map it to LangChain's format
        for msg in request.messages:
            role = "assistant" if msg["role"] == "ai" else "user"
            formatted_messages.append((role, msg["content"]))

        # 4. Feed the ENTIRE history to the LangGraph Agent
        response = agent.invoke({"messages": formatted_messages})
        
        raw_content = response["messages"][-1].content
        
        if isinstance(raw_content, list):
            final_answer = raw_content[0].get("text", str(raw_content))
        else:
            final_answer = str(raw_content)
            
        return {"status": "success", "reply": final_answer}
    
    except Exception as e:
        return {"status": "error", "reply": str(e)}
# Add a simple health check route
@app.get("/")
def health_check():
    return {"status": "API is running. AI is awake."}