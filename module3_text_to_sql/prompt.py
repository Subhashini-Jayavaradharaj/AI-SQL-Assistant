from langchain_core.prompts import PromptTemplate

TEXT_TO_SQL_PROMPT = PromptTemplate(
    input_variables=["schema", "question"],
    template="""
You are an expert SQL generator.

Database schema:
{schema}

User question:
{question}

Rules:
- Generate ONLY valid SQL
- Do NOT explain
- Do NOT use markdown
- Use correct table and column names

SQL:
"""
)
