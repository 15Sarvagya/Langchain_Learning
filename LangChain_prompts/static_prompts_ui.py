from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
import  streamlit as st
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=1.8, max_output_tokens=200)
st.header("Research Paper Generator")
user_input = st.text_input("Enter your research topic here")
if st.button("Generate Research Paper"):
    result = model.invoke(user_input)
    st.write(result.text)