"""Manual test demonstrations for add_virtual_column function."""

import pandas as pd
from solution import add_virtual_column

# Example 1: Addition
df = pd.DataFrame([[10, 5], [20, 8]], columns=["salary_base", "bonus"])
result = add_virtual_column(df, "salary_base + bonus", "total")
print("1. Addition - salary_base + bonus:\n", result, "\n")

# Example 2: Subtraction
df = pd.DataFrame([[100, 30], [150, 45]], columns=["revenue", "expenses"])
result = add_virtual_column(df, "revenue - expenses", "profit")
print("2. Subtraction - revenue - expenses:\n", result, "\n")

# Example 3: Multiplication
df = pd.DataFrame([[4, 3], [5, 6]], columns=["quantity", "price"])
result = add_virtual_column(df, "quantity * price", "total_cost")
print("3. Multiplication - quantity * price:\n", result, "\n")

# Example 4: Error - Invalid column name (contains numbers)
df = pd.DataFrame([[10, 20]], columns=["col_a", "col_b"])
result = add_virtual_column(df, "col_a + col_b", "result123")
print("4. Error - Invalid name 'result123' (numbers not allowed):", result.empty, "\n")

# Example 5: Error - Non-existent column
df = pd.DataFrame([[10, 20]], columns=["col_a", "col_b"])
result = add_virtual_column(df, "col_a + col_c", "result")
print("5. Error - Non-existent column 'col_c':", result.empty)
