from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
import os
import shutil
from extract import pypdfloader
import streamlit as st







def create_kb():
    persist_dir = r'C:\Users\venky\OneDrive\Desktop\chromadbb'

    embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    # 1. CHECK IF THE FOLDER ALREADY EXISTS ON YOUR DESKTOP
    if os.path.exists(persist_dir):
        print("\n📂 Database folder found! Loading existing connection instantly...")
        # Just open the connection directly without reading the PDF or splitter!
        return Chroma(
            persist_directory=persist_dir, 
            embedding_function=embeddings_model
        )
        
    # 2. FALLBACK: Only runs if the folder does not exist (the very first time)
    print("\n Database not found. Processing your PDF layout from scratch...")
    docs = pypdfloader()
    
    combined_text = "\n\n".join([page.page_content for page in docs])
    doc = Document(page_content=combined_text, metadata={"source": "Langchain_demo.pdf"})
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    chunks = text_splitter.split_documents([doc])
    
    # Build and save it permanently
    vector_store = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings_model, 
        persist_directory=persist_dir
    )
    print("✅ New database successfully built and saved onto your Desktop!")
    return vector_store



if __name__ =="__main__":
    create_kb()