from module3_text_to_sql.service import generate_sql
from module4_sql_executor.service import run_query

def main():
    print("\n🤖 AI SQL Assistant (Work-Level Version)")
    print("--------------------------------------")

    # User input
    question = input("\nEnter your question: ")

    # Generate SQL + Explanation
    sql_query, explanation = generate_sql(question)

    # Handle invalid questions
    if sql_query is None:
        print("\n❌ Error:")
        print(explanation)
        return

    # Show generated SQL
    print("\n✅ Generated SQL:")
    print(sql_query)

    # Show explanation (Explainable AI)
    print("\n🧠 Explanation:")
    print(explanation)

    # Execute SQL
    try:
        result = run_query(sql_query)

        print("\n📊 Query Result:")
        if result.empty:
            print("No records matched your query.")
        else:
            print(result)

    except Exception as e:
        print("\n❌ SQL Execution Error:")
        print(e)


if __name__ == "__main__":
    main()
