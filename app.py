import chainlit as cl
from backend.loaders import load_file
from backend.rag import create_vectorstore, get_rag_chain
from langchain_core.messages import HumanMessage, AIMessage

# --- Define the comprehensive list of allowed file types (MIME types) ---
ALLOWED_MIME_TYPES = [
    "text/plain", 
    "application/pdf", 
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document", # .docx
    "application/msword", # .doc
    "application/vnd.ms-word" # .doc alternative
]

async def process_files(files):
    all_docs = []
    
    msg = cl.Message(content=f"⚙️ Starting processing of {len(files)} file(s)...", author="OmniRAG")
    await msg.send()

    for i, file in enumerate(files):
        msg.content = f"⚙️ Step 1/2: Loading document **{i + 1} of {len(files)}**: `{file.name}`..."
        await msg.update()
        
        docs = load_file(file.path)
        
        if docs:
            all_docs.extend(docs)
        else:
            await cl.Message(content=f"⚠️ Warning: Could not read `{file.name}`. Skipping file.", author="OmniRAG").send()

    if not all_docs:
        await cl.Message(content="❌ No valid documents found. Please check file types.", author="OmniRAG").send()
        return

    msg.content = f"⚙️ Step 2/2: Building Knowledge Base with {len(all_docs)} segments. This may take a moment..."
    await msg.update()
    
    try:
        vectorstore = create_vectorstore(all_docs)
        chain = get_rag_chain(vectorstore)
    except Exception as e:
        await cl.Message(content=f"❌ ERROR: Failed to create Knowledge Base. Error: `{e}`", author="OmniRAG").send()
        return

    cl.user_session.set("chain", chain)
    cl.user_session.set("history", []) 
    
    # FIX: Correct update method
    msg.content = f"✅ **{len(files)} Documents Processed!**\n\nI am ready to answer your questions."
    await msg.update()

@cl.on_chat_start
async def start():
    files = None
    while files is None:
        files = await cl.AskFileMessage(
            content="## 👋 **Welcome to OmniRAG** \n\nPlease upload your documents (PDF, DOCX, TXT), selecting multiple files **at once**, to begin.",
            accept=ALLOWED_MIME_TYPES,
            max_size_mb=500,
            max_files=20, 
            timeout=180,
            author="OmniRAG"
        ).send()

    await process_files(files)

@cl.on_message
async def main(message: cl.Message):
    if message.elements:
        files = [file for file in message.elements if file.path]
        if files:
            await process_files(files)
            return

    chain = cl.user_session.get("chain")
    history = cl.user_session.get("history")
    
    if not chain:
        await cl.Message(content="⚠️ Please upload a document first.", author="OmniRAG").send()
        return

    res = await chain.ainvoke({
        "input": message.content,
        "chat_history": history
    })
    
    history.append(HumanMessage(content=message.content))
    history.append(AIMessage(content=res))
    cl.user_session.set("history", history[-10:])

    await cl.Message(content=res, author="OmniRAG").send()