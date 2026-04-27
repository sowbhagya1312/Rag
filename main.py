from loader.pdf_loader import load_all_pdfs
from processing.chunking import chunk_documents
from embeddings.embedder import model, get_embeddings
from vectorstore.faiss_store import create_index
from rag.retrieval import retrieve
from llm.groq_client import ask_groq

# Step 1: Load ALL PDFs
documents = load_all_pdfs("data")

# Step 2: Chunk
chunks = chunk_documents(documents)

# Step 3: Embed
embeddings = get_embeddings(chunks)

# Step 4: Store
index = create_index(embeddings)

# Step 5: Query
query = input("Ask your question: ")

# Step 6: Retrieve
results = retrieve(query, model, index, chunks)

# Combine context
context = ""
for r in results:
    context += f"\nFrom {r['source']}:\n{r['text']}\n"

# Step 7: Ask LLM
answer = ask_groq(context, query)

print("\nAnswer:\n", answer)