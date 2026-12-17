from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
llm = GoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0.7,)
result = llm.invoke("Write a poem about the ocean.")
print("result:", result) 