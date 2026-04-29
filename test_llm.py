from llm_sql import generate_sql

query = "top 5 customers by number of orders"

sql = generate_sql(query)

print("\nGenerated SQL:\n")
print(sql)