from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("sqlite:///weather.db", echo=False)

# List tables
tables = engine.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
print("📂 Tables in database:", tables)

# Preview first 5 rows
df = pd.read_sql("SELECT * FROM weather LIMIT 5;", engine)
print("\n🔹 First 5 rows:")
print(df)
