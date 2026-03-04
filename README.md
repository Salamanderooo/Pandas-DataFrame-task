# Pandas DataFrame Virtual Column

Add calculated columns to pandas DataFrames using basic arithmetic operations.

## Quick Start

```python
import pandas as pd
from solution import add_virtual_column

df = pd.DataFrame([[1, 2], [3, 4]], columns=["value_a", "value_b"])
result = add_virtual_column(df, "value_a + value_b", "sum_col")
```

**Output:**
```
   value_a  value_b  sum_col
0        1        2        3
1        3        4        7
```

## Function: `add_virtual_column(df, rule, new_column)`

**Parameters:**
- `df`: Your DataFrame
- `rule`: Calculation like `"col_a + col_b"`
- `new_column`: Name of the new column

**Returns:** Updated DataFrame, or empty DataFrame if validation fails

**Validation:**
- Column names: letters & underscores only
- Columns must exist in DataFrame
- Operators: `+`, `-`, `*` only

## Examples

**Addition:** `result = add_virtual_column(df, "salary + bonus", "total")`

**Error - Invalid name:** `add_virtual_column(df, "a + b", "result123")` → returns empty (has numbers)

**Error - Missing column:** `add_virtual_column(df, "col_a + col_x", "result")` → returns empty

## Testing

```bash
python manual_test.py        # View examples
python -m pytest test_virtual_column_1.py -v   # Run all tests
```

## Install

```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.7+
- pandas >= 1.3.0
