from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()  # Load environment variables from .env file

embedder = NVIDIAEmbeddings(model="nvidia/nv-embedqa-mistral-7b-v2", dimension=32)

documents = [
    "Virat Kohli is an Indian cricketer. his highest score in ODI is 183.",
    "MS Dhoni is a former Indian cricket team captain. Greatest Test score of 224.",
    "Ravindra Jadeja is an all-rounder in the Indian cricket team. wickets in Test matches are 293.",
    "TYuvraj Singh is known for his aggressive batting style. He scored 362 runs in the 2011 World Cup. Sixes hit: 59.",
    "Virendra Sehwag is famous for his explosive batting. He has a triple century in Test cricket. Highest Test score: 319.",
    "Ravi is new cricketr in ICT"
]

query = "who has recently did debut for india"

document_result = embedder.embed_documents(documents)
query_result = embedder.embed_query(query)


scores = cosine_similarity([query_result], document_result)[0]

index, score = (sorted(list(enumerate(scores)), key=lambda x: x[1], reverse=True)[0])

print(query)

print("Most relevant document:", documents[index])