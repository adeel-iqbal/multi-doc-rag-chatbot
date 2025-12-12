import os
import uuid
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableBranch
from langchain_core.output_parsers import StrOutputParser

def create_vectorstore(docs):
    """
    Splits documents and stores them in ChromaDB (Persistent & Crash-proof).
    """
    session_id = str(uuid.uuid4())
    persist_path = f"./chroma_db/{session_id}"

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    
    # FIX: Use lighter, stable embedding model (text-embedding-ada-002)
    embedding_model = OpenAIEmbeddings(model="text-embedding-ada-002")
    
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embedding_model,
        persist_directory=persist_path
    )
    return vectorstore

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def get_rag_chain(vectorstore):
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7)
    retriever = vectorstore.as_retriever()

    # --- 1. Contextualize (History) ---
    context_system_prompt = """Given a chat history and the latest user question 
    which might reference context in the chat history, formulate a standalone question 
    which can be understood without the chat history. Do NOT answer the question, 
    just reformulate it if needed and otherwise return it as is."""
    
    context_prompt = ChatPromptTemplate.from_messages([
        ("system", context_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])
    
    history_aware_rewriter = context_prompt | llm | StrOutputParser()

    # --- 2. Professional Answer ---
    qa_system_prompt = """You are a highly professional and intelligent AI document assistant. 
    Your goal is to explain complex information from the provided documents clearly and thoroughly.
    
    Guidelines:
    - Use a professional yet conversational tone.
    - If the answer is complex, break it down into bullet points.
    - Provide detailed explanations, not just one-liners.
    - If the context doesn't contain the answer, politely state that the document does not cover that topic.
    
    Context:
    {context}"""
    
    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", qa_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])

    rag_chain = (
        RunnablePassthrough.assign(
            context=RunnableBranch(
                (lambda x: bool(x.get("chat_history")), history_aware_rewriter | retriever | format_docs),
                (lambda x: not x.get("chat_history"), (lambda x: x["input"]) | retriever | format_docs),
                (lambda x: x["input"]) | retriever | format_docs
            )
        )
        | qa_prompt
        | llm
        | StrOutputParser()
    )
    
    return rag_chain