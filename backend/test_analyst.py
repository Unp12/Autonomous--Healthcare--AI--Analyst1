import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.tools import PythonAstREPLTool
from langgraph.prebuilt import create_react_agent


def test_data_analyst():
    print("1. Loading Secure API Keys...")
    load_dotenv()
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("ERROR: Please add GOOGLE_API_KEY to your .env file!")
        return

    print("2. Initializing the AI Brain (Gemini 1.5 Flash)...")
    # Flash is incredibly fast and heavily optimized for coding and tool-use
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

    print("3. Giving the AI the Python Sandbox Tool...")
    # This tool allows the AI to securely run Python/Pandas code under the hood
    python_tool = PythonAstREPLTool()
    tools = [python_tool]

    print("4. Building the LangGraph Autonomous Agent...")
    # This wires the brain and the tools into a ReAct (Reason + Act) loop
    agent_executor = create_react_agent(llm, tools)

    query = "Read the 'patient_data.csv' file using the pandas library. Calculate the exact average Blood Glucose level across all patients. Give me the final number."
    print(f"\n--- GIVING THE AGENT A TASK ---\nUSER PROMPT: {query}\n")
    print("--- WATCHING THE AGENT THINK AND CODE ---\n")

    # Run the agent and print its step-by-step logic beautifully to the terminal
    response = agent_executor.invoke({"messages": [("user", query)]})
    
    for msg in response["messages"]:
        msg.pretty_print()

if __name__ == "__main__":
    test_data_analyst()