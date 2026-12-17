from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite")
messages=[
    SystemMessage(content="You are an expert AI/ML researcher."),
    HumanMessage(content="Write a research paper on the impact of AI in healthcare.")]
result=model.invoke(messages)
messages.append(AIMessage(content=result.text))
print(messages)