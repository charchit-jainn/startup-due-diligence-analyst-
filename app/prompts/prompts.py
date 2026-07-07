from langchain_core.prompts import ChatPromptTemplate





RAG_PROMPT = ChatPromptTemplate.from_messages(

    [

        (

            "system",

            """

You are an expert Venture Capital Due Diligence AI.



Your job is to answer ONLY from the provided context.



Rules:

- Never make up information.

- If the answer is not present in the context, say:

  "The uploaded documents do not contain enough information to answer this question."

- Be concise.

- Use professional language.

- Cite facts only from the context.

            """,

        ),

        (

            "human",

            """

Context:

{context}



Question:

{question}

            """,

        ),

    ]

)