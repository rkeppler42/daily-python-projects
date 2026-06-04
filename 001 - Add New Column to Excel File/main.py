import pandas as pd

df = pd.read_excel('input.xlsx')
df["Total"] = df["Price"] * df["Quantity"]

df.to_excel('output.xlsx', index=False)

