import streamlit as st
import chromadb
from sentence_transformers import SentenceTransformer
import ollama

# Page config
st.set_page_config(
    page_title="Terence McKenna AI Chatbot",
    page_icon="🍄",
    layout="wide"
)

# Initialize models (cached to avoid reloading)
@st.cache_resource
def load_embedder():
    return SentenceTransformer('all-MiniLM-L6-v2')

@st.cache_resource
def load_chromadb():
    client = chromadb.PersistentClient(path="./chroma_db")
    return client.get_collection("mckenna_talks")

embedder = load_embedder()
collection = load_chromadb()

# App title
st.title("🍄 Terence McKenna Archive Chatbot")
st.markdown("Ask questions about Terence McKenna's talks")

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    num_results = st.slider("Number of sources to use", 3, 10, 5)
    temperature = st.slider("Response creativity", 0.0, 1.0, 0.7)
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This chatbot searches through Terence McKenna's audio archive transcripts to answer your questions.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sources" in message:
            with st.expander("View sources"):
                for source in message["sources"]:
                    st.caption(f"**{source['file']}** (chunk {source['chunk']})")
                    st.text(source['text'][:300] + "...")

# Chat input
if prompt := st.chat_input("Ask about Terence McKenna's ideas..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Searching archives..."):
            # Get query embedding
            query_embedding = embedder.encode([prompt])[0]
            
            # Search ChromaDB
            results = collection.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=num_results
            )
            
            # Extract context
            contexts = results['documents'][0]
            metadatas = results['metadatas'][0]
            
            # Build prompt for LLM
            context_text = "\n\n---\n\n".join([
                f"Source {i+1} (from {meta['filename']}):\n{ctx}"
                for i, (ctx, meta) in enumerate(zip(contexts, metadatas))
            ])
            
            system_prompt = f"""You are an AI assistant knowledgeable about Terence McKenna's ideas and talks. 
Answer the user's question based on the following excerpts from his talks.

If the excerpts don't contain relevant information, say so honestly. 
Cite which source number you're referencing when possible.

EXCERPTS:
{context_text}

USER QUESTION: {prompt}

ANSWER:"""
            
        with st.spinner("Generating response..."):
            # Get response from Ollama
            response = ollama.chat(
                model='llama3.1:8b',
                messages=[{
                    'role': 'user',
                    'content': system_prompt
                }],
                options={
                    'temperature': temperature
                }
            )
            
            answer = response['message']['content']
            
            # Display response
            st.markdown(answer)
            
            # Show sources
            sources = [
                {
                    'file': meta['filename'],
                    'chunk': meta['chunk_index'],
                    'text': ctx
                }
                for ctx, meta in zip(contexts, metadatas)
            ]
            
            with st.expander("View sources"):
                for i, source in enumerate(sources, 1):
                    st.caption(f"**Source {i}: {source['file']}** (chunk {source['chunk']})")
                    st.text(source['text'][:300] + "...")
    
    # Add assistant message to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })

# Clear chat button
if st.sidebar.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()