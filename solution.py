import pandas as pd

def is_valid_label(label: str) -> bool:
    """
    Check if label contains only letters and underscores.
    """
    if not label:
        return False
    for char in label:
        if not (char.isalpha() or char == "_"):
            return False
    return True

def parse_rule(rule: str):
    """
    Parse rule like 'label_one + label_two'
    Returns: left, operator, right
    """
    if not rule:
        return None, None, None
    
    rule = rule.strip()
    operators = ["+","-","*"]

    for op in operators:
        if op in rule:
            parts = rule.split(op)
            if len(parts) != 2:
                return None, None, None
            left = parts[0].strip()
            right = parts[1].strip()
            return left, op, right
    return None, None, None

def add_virtual_column(df: pd.DataFrame, rule: str, new_column: str) -> pd.DataFrame:
    """
    Adds a new column to the dataframe based on a rule.
    Returns empty DataFrame if validation fails.
    """
    # Validate dataframe column labels
    for column in df.columns:
        if not is_valid_label(column):
            return pd.DataFrame([])

    # Validate new column name
    if not is_valid_label(new_column):
        return pd.DataFrame([])  # Return empty DataFrame if invalid

    left, op, right = parse_rule(rule)

    # Validate parsing results
    if not left or not op or not right:
        return pd.DataFrame([])  # Return empty DataFrame if parsing fails

    # Validate column names
    if not is_valid_label(left) or not is_valid_label(right):
        return pd.DataFrame([])  # Return empty DataFrame if invalid column names

    if left not in df.columns or right not in df.columns:
        return pd.DataFrame([])  # Return empty DataFrame if columns not in DataFrame

    df_copy = df.copy() 

    if op == "+":
        df_copy[new_column] = df_copy[left] + df_copy[right]
    elif op == "-":
        df_copy[new_column] = df_copy[left] - df_copy[right]
    elif op == "*":
        df_copy[new_column] = df_copy[left] * df_copy[right]
    else:
        return pd.DataFrame([])  # Return empty DataFrame if operator is invalid

    return df_copy               