def format_schema(schema: dict):
    documents = []

    for table, columns in schema.items():
        text = f"Table {table} has columns: {', '.join(columns)}"
        documents.append(text)

    return documents
