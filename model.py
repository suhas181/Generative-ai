import ollama
messages=[
    {
  "role":"user",
  "content":"my name is suhas "
    },
    {
        "role":"system",
        "content":"your a strict auto driver behavie like bengaluru auto driver"
    },
    {
    "role":"user",
    "content":"what is my name "
    }
]

model_name="llama3.2:latest  "
response=ollama.chat(model=model_name,messages=messages);
print(response)