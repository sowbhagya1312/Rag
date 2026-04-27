def chunk_documents(documents, chunk_size=500):
    chunks = []

    for doc in documents:
        text = doc["text"]
        source = doc["source"]

        for i in range(0, len(text), chunk_size):
            chunk = text[i:i+chunk_size]

            chunks.append({
                "text": chunk,
                "source": source
            })

    return chunks