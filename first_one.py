import ollama
response=ollama.generate (model= "llama3.2:latest", prompt="explin me how i works ")
print (response.response)