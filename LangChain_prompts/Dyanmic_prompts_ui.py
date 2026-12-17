from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate ,load_prompt 
import  streamlit as st
st.header("Research Paper Generator")
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7)
paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )
style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 
length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )
user_input = st.text_input("Enter your specific question or topic related to the research paper here")  
#template
template = load_prompt("template.json")

if st.button("Generate Research Paper"):
    chain =template | model
    result=chain.invoke({
    'paper_input': paper_input,
    'style_input': style_input,
    'length_input': length_input,
    'user_input': user_input
})
    st.write(result.text)