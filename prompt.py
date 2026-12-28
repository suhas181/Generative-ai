
import ollama

# Select the local LLM
model_name = "llama3.2:latest"

# 1. ROLE
system_role = """
You are an experienced software engineer
and career mentor.
"""

# 2. TASK + 3. CONSTRAINTS + 4. FORMAT + 5. EXAMPLE
user_prompt = """
Create a 7-day Java learning roadmap for a beginner.

CONSTRAINTS:
- The student can study 2 hours per day.
- Use simple English.
- Focus on practical learning.

FORMAT:
Return exactly 7 bullet points.
Each day must contain:
- Topic
- Learning task
- Practice exercise

EXAMPLE:
Day 1:
Topic: Java Variables
Task: Learn variables and data types.
Practice: Write 5 simple Java programs.

Now generate the complete 7-day roadmap.
"""

# Prepare messages
messages = [
    {
        "role": "system",
        "content": system_role
    },
    {
        "role": "user",
        "content": user_prompt
    }
]

# Send prompt to Ollama
response = ollama.chat(
    model=model_name,
    messages=messages
)

# Display AI response
print(response["message"]["content"])
