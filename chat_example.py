from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma3:4b", temperature=0)
messages = [
    (
        "system",
        "You are a professional translator from English to Dutch. Translate following sentences."
    ),
    (
        "human",
        "I eat potatoes"
    ),
    (
        "human",
        "I am great and amazing"
    )
]
ai_msg = llm.invoke(messages)
print(ai_msg.content)
