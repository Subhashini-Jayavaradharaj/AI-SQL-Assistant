from module2_schema_rag.schema_formatter import format_schema
from module2_schema_rag.vector_store import store_schema, query_schema


def initialize_rag(schema):
    docs = format_schema(schema)
    store_schema(docs)


def retrieve_relevant_schema(question):
    return query_schema(question)
