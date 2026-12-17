from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite")
chat_history=[
     SystemMessage(content="You are a helpful AI assistant.")]
while True:
    user_input=input("You:")
    if user_input=="exit":
        break
    chat_history.append(HumanMessage(content=user_input))
    result=model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.text))
    print("Bot:", result.text)
print("Chat History:", chat_history)
