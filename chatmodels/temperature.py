from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

model = ChatGroq( model="llama-3.3-70b-versatile",
    temperature=0.5, max_completion_tokens=100)

result = model.invoke("Who is Virat Kohli")

print("Response from Groq model:", result.content)