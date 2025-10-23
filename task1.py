#%%
import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:

    valid_label_pattern = r'^[A-Za-z_]+$'
    if not re.match(valid_label_pattern, new_column):
        return pd.DataFrame([])


    allowed_ops = ['+', '-', '*']


    role = role.strip().replace(" ", "")


    if not re.match(r'^[A-Za-z_+\-*]+$', role):
        return pd.DataFrame([])


    tokens = re.split(r'[\+\-\*]', role)
    tokens = [t for t in tokens if t]


    for t in tokens:
        if t not in df.columns:
            return pd.DataFrame([])


    try:
        new_values = eval(role, {"__builtins__": None}, df.to_dict("series"))
        df_result = df.copy()
        df_result[new_column] = new_values
        return df_result
    except Exception:
        return pd.DataFrame([])

#%%
fruits_sales = pd.DataFrame({
    "name": ["banana", "apple"],
    "quantity": [10, 3],
    "price": [10, 1]
})

sales_total = add_virtual_column(fruits_sales, "quantity * price", "price_total")
print(sales_total)
#%%
