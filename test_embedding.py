from app.rag.embeddings import EmbeddingService
embedding=EmbeddingService().model
vector=embedding.embed_query("openai buld ai model")
print(len(vector))