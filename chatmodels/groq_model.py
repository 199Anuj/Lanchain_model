import sys
print("Groq_model Python:", sys.executable)


from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

model = ChatGroq( model="llama-3.3-70b-versatile",
    temperature=1.5)
review = model.with_structured_output({"name": "string", "age": "integer"})
result = model.invoke("Who is Virat Kohli")

print("Response from Groq model:", result)