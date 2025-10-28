from langchain_ollama import OllamaEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

embeddings = OllamaEmbeddings(model="mxbai-embed-large")

texts = (
    "LangChain is the framework for building context-aware reasoning applications",
    "LangGraph is a library for building stateful, multi-actor applications with LLMs"
)
vectorstore = InMemoryVectorStore.from_texts(
    texts,
    embedding=embeddings,
)

retriever = vectorstore.as_retriever()
retrieved_documents = retriever.invoke("What is LangChain?")
print(retrieved_documents[0].page_content)

retrieved_documents = retriever.invoke("What is LangGraph?")
print(retrieved_documents[0].page_content)

two_vectors = embeddings.embed_documents(texts)
for vector in two_vectors:
    print(str(vector)[:100])  # Show the first 100 characters of the vector
