from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
chat_model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=1.8, max_output_tokens=200)

result = chat_model.invoke("write a easy on dhoni imact on cricket")
print(result.text)