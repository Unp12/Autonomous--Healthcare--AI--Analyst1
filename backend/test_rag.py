import os
os.environ['HF_HOME'] = './models_cache' # Forces the AI model to download locally

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# ... rest of your imports ...


from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def build_and_test_faiss():
    print("1. Loading medical document...")
    loader = TextLoader("sample_medical.txt")
    documents = loader.load()

    print("2. Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
    chunks = text_splitter.split_documents(documents)
    print(f"   -> Created {len(chunks)} chunks.")

    print("3. Generating embeddings and building FAISS database...")
    # Using a lightweight, open-source embedding model so you don't waste API credits
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(chunks, embeddings)

    print("4. Saving database locally...")
    vectorstore.save_local("faiss_medical_index")
    print("   -> Database saved as 'faiss_medical_index' folder.")

    print("\n--- TESTING RETRIEVAL ---")
    query = "What is the recommended first-line medication?"
    print(f"USER QUESTION: {query}")
    
    # Search the database for the most relevant chunk
    docs = vectorstore.similarity_search(query, k=1)
    
    print(f"DATABASE FOUND: {docs[0].page_content}")

if __name__ == "__main__":
    build_and_test_faiss()