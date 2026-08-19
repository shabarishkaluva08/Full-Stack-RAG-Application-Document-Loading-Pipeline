import streamlit as st
import os 

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser



# 1. Page Configuration & Layout
st.set_page_config(page_title=" AI Chatbot", page_icon="🛡️", layout="centered")

st.title("🛡️  AI — RAG Assistant")
st.write("Ask any question regarding your technical documentation or resume below.")

# 2. Cached Initialisation (Speeds up loading on browser refreshes)
@st.cache_resource
def load_rag_pipeline():
    # Load embedding model properties
    embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Establish connection to the local database on your desktop
    persist_dir = r'C:\Users\venky\OneDrive\Desktop\chromadbb'
    vector_store = Chroma(persist_directory=persist_dir, embedding_function=embeddings_model)
    retriever = vector_store.as_retriever(search_type='similarity', search_kwargs={'k': 4})
    
    # Configure your Gemini LLM Brain
    Gemini = st.secrets["GEMINI_API_KEY"]
    llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", temperature=0.0, google_api_key=Gemini)
    
    # Setup the prompt blueprint layout
    prompt_template = ChatPromptTemplate.from_template(
        """
        Answer the question based on the context below. If you don't know the answer, say "I don't know".
        
        Context:
        {context}
        
        Question: {question}
        """
    )
    
    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])
        
    # Compile the active pipeline assembly line
    ragchain = (
        RunnableParallel({"context": retriever | format_docs, "question": RunnablePassthrough()})
        | prompt_template
        | llm 
        | StrOutputParser()
    )
    return ragchain

# Load the chain into the UI session
try:
    ragchain = load_rag_pipeline()
    st.success("🤖 Local Knowledge Base Connection Active!")
except Exception as init_error:
    st.error(f"Failed to connect to database or API: {init_error}")

# 3. User Interface Input Form
user_question = st.text_input("💬 Enter your question here:", placeholder="e.g., What are the main project architectures?")

# 4. Trigger Execution on Button Click
if st.button("Generate Answer", type="primary"):
    if user_question.strip() == "":
        st.warning("Please type a valid question first.")
    else:
        # Show an interactive loading spinner while Gemini reads the database text
        with st.spinner("Searching document coordinates and generating response..."):
            try:
                # Invoke our trusted RAG chain directly from the UI value string
                response = ragchain.invoke(user_question)
                
                # Render the final clean answer block beautifully inside a container box
                st.subheader("💡 AI Response:")
                st.info(response)
                
            except Exception as execution_error:
                st.error(f"An error occurred during text generation: {execution_error}")
