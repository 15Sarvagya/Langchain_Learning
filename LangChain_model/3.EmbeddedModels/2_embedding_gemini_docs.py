from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv  
load_dotenv()

docs=["What is the capital of India?",
      "What is the capital of USA?",
      "What is the capital of UK?",
      "What is the capital of Australia?",
    ]
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",output_dimensionality=32)
result = embeddings.embed_documents(docs)
print("result:", result)