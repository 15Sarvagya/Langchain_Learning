from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
#text = "What is the capital of India?"
docs = ["What is the capital of India?",
        "What is the capital of USA?",  
        "What is the capital of UK?",
        "What is the capital of Australia?",
        ]
result = embeddings.embed_documents(docs)
print("result:", result)