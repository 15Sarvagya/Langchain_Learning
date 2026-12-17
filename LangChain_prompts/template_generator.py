from langchain_core.prompts import PromptTemplate
template = PromptTemplate(
    template="""You are an expert AI/ML researcher.

    Research Paper: {paper_input}

    Explanation Style: {style_input}

    Explanation Length: {length_input}

    User Question: {user_input}

    Explain the research paper according to the selected
    style and length.

    Be technically accurate. Use examples, equations,
    and code wherever relevant.
    """,
    input_variables=[
        'paper_input',
        'style_input',
        'length_input',
        'user_input'
    ]
    )
template.save("template.json")