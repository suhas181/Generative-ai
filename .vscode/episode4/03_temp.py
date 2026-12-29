from langchain_ollama import ChatOllama

model_name = "llama3.2:latest"
temps = [0, 0.5, 1.2]

for temp in temps:
    llm = ChatOllama(model=model_name, temperature=temp)

    response = llm.invoke("What is AI?")

    print(f"Temperature: {temp}, Output: {response.content}")
    # Learning LangChain temperature parameters