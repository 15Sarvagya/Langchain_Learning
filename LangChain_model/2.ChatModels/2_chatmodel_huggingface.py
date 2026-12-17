from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
print("Token loaded:", token is not None)
llm= HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation")
model = ChatHuggingFace(llm=llm)
result=model.invoke("president of india?")
print(result.text)