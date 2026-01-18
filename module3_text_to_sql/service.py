import re
from datetime import datetime

# Allowed tables and columns (schema safety)
ALLOWED_SCHEMA = {
    "students": ["id", "name", "marks", "department"]
}

def validate_question(question: str) -> bool:
    """
    Ensure the question is related to available schema
    """
    keywords = ["student", "students", "marks", "department"]
    return any(word in question.lower() for word in keywords)


def generate_sql(question: str):
    """
    Returns:
    - sql_query
    - explanation
    """

    q = question.lower()

    # ❌ Safety check
    if not validate_question(q):
        return None, "The requested information is not available in the current database schema."

    # 🔢 COUNT support (aggregation)
    if "how many" in q or "count" in q:
        sql = "SELECT COUNT(*) AS total_students FROM students;"
        explanation = "This query counts the total number of students."
        return sql, explanation

    # 📈 Marks greater than
    if "more than" in q:
        numbers = re.findall(r"\d+", q)
        if numbers:
            sql = f"""
SELECT name, marks
FROM students
WHERE marks > {numbers[0]};
""".strip()
            explanation = f"This query retrieves student names and marks where marks are greater than {numbers[0]}."
            return sql, explanation

    # 🏫 Department filter
    if "department" in q:
        for dept in ["cse", "ece", "eee"]:
            if dept in q:
                sql = f"""
SELECT name, department
FROM students
WHERE department = '{dept.upper()}';
""".strip()
                explanation = f"This query retrieves students from the {dept.upper()} department."
                return sql, explanation

    # 📋 Default
    sql = "SELECT * FROM students;"
    explanation = "This query retrieves all student records."
    return sql, explanation
