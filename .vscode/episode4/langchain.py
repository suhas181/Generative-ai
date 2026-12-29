from langchain_ollama import ChatOllama 
model_name = "gemma3:270m"
llm=ChatOllama(model=model_name)
response=llm.invoke("What is Ai?")
print(response.content)