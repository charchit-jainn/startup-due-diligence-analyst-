from app.rag.retriever import Retriever

retriever = Retriever()

query = "What is the startup's business model?"

documents = retriever.retrieve(query)

print("\nRetrieved Chunks:\n")

for index, document in enumerate(documents, start=1):
    print(f"Chunk {index}")
    print("-" * 50)
    print(document.page_content)
    print()