import os
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

print("Loading embedding model...")
# Load sentence transformer model
embedder = SentenceTransformer('all-MiniLM-L6-v2')

print("Initializing ChromaDB...")
# Initialize ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

# Create or get collection
collection = client.get_or_create_collection(
    name="mckenna_talks",
    metadata={"description": "Terence McKenna talk transcripts"}
)

def chunk_text(text, chunk_size=1000, overlap=200):
    """Split text into overlapping chunks"""
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        if len(chunk.strip()) > 100:  # Skip very small chunks
            chunks.append(chunk)
    
    return chunks

# Process all transcripts
transcript_dir = 'transcripts'
transcript_files = [f for f in os.listdir(transcript_dir) if f.endswith('.txt')]

print(f"Found {len(transcript_files)} transcripts to process\n")

total_chunks = 0

for i, transcript_file in enumerate(transcript_files, 1):
    print(f"[{i}/{len(transcript_files)}] Processing: {transcript_file}")
    
    # Load transcript
    with open(os.path.join(transcript_dir, transcript_file), 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Chunk the text
    chunks = chunk_text(text)
    print(f"  Created {len(chunks)} chunks")
    
    # Generate embeddings for all chunks at once
    embeddings = embedder.encode(chunks, show_progress_bar=False)
    
    # Prepare data for ChromaDB
    ids = [f"{transcript_file}_{j}" for j in range(len(chunks))]
    metadatas = [{
        'source': transcript_file,
        'filename': transcript_file,
        'chunk_index': j,
        'total_chunks': len(chunks)
    } for j in range(len(chunks))]
    
    # Add to collection
    collection.add(
        embeddings=embeddings.tolist(),
        documents=chunks,
        metadatas=metadatas,
        ids=ids
    )
    
    total_chunks += len(chunks)
    print(f"  ✓ Added to database")

print(f"\n=== Complete ===")
print(f"Total chunks in database: {total_chunks}")