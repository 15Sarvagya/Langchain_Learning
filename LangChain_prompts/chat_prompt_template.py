from langchain_core.prompts import ChatPromptTemplate
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {domain}."),
    ("human", "Write a research paper on {topic}.")
])
prompt = chat_template.invoke({
    'domain': 'AI/ML research','topic': 'the impact of AI in healthcare'})
print(prompt)