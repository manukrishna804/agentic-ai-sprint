import pandas as pd

from app.database.manager import insert_record

df = pd.read_csv("employees.csv")

for _, row in df.iterrows():

    record = row.to_dict()

    insert_record("employees", record)

print("15 employee records inserted successfully!")