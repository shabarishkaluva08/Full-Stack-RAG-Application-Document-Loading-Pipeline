from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough , RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma 
from extract import pypdfloader 
from langchain_huggingface import HuggingFaceEmbeddings
import os
import streamlit as st
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pydantic import BaseModel ,Field
from typing import List
from dotenv import load_dotenv
import tempfile
from ingestion import create_kb

import extract


load_dotenv()

@st.cache_resource
def rag_system():

    Gemini = os.getenv("GOOGLE_API_KEY")

    embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    shab = create_kb()





    # 3. Call the smart function
    vector_store = shab
    retriver = vector_store.as_retriever(search_type='similarity_score_threshold', search_kwargs={'k':4  ,"score_threshold":  0.01  })
    llm=ChatGoogleGenerativeAI(model='gemini-3.6-flash' , google_api_key=Gemini , temperature=0.0)



    #RAG prompt Template
    prompt_template =ChatPromptTemplate.from_template(

        
    """
    You are an absolute, strict factual assistant. Your task is to answer the user's question using ONLY the provided context below.

    CRITICAL SECURITY RULES:
    1. Assess whether the provided context actually answers or relates to the user's question.
    2. If the context discusses software programming (like LangChain, loaders, or code) but the user is asking about history, world politics, wars, or unrelated topics, you MUST recognize that the context is irrelevant.
    3. If the context is missing, empty, or completely irrelevant to the question, reply exactly with: "I'm sorry, but that topic is not present in the provided technical documentation."

    CONTEXT:
    {context}
    
    QUESTION: {question}
    
    ANSWER:
    """
         )



    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])

    #rag chain
    # Create the working RAG chain layout
    ragchain = (
        RunnableParallel({"context": retriver | format_docs, 
            "question": RunnablePassthrough()})
        | prompt_template
        | llm 

        | StrOutputParser()  # Added the missing | pipe on the line above
    )

    return ragchain


ragchain = rag_system()

if __name__ =="__main__":

       # Test query that should trigger your template fallback rule
            off_topic_query = "explain about the iran war"
            
            try:
                # Run the full chain assembly line
                final_answer = ragchain.invoke(off_topic_query)
                print("\n=== GEMINI ANSWER ===")
                print(final_answer)
                print("=====================\n")
            except Exception as e:
                print(f"Chain execution stopped by error: {e}")
    

        
     