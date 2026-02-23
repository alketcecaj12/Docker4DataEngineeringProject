import wbgapi as wb
import pandas as pd
from sqlalchemy import create_engine
import os

# Fetch data
df = wb.data.DataFrame('NY.GDP.PCAP.CD', ['ALB', 'GRC', 'ITA', 'DNK'], mrv=12)
df = df.reset_index()
df.columns = ['country'] + [str(c) for c in df.columns[1:]]
print("Data fetched successfully")
print(df)

# Connect to PostgreSQL and load
db_url = os.environ.get('DATABASE_URL')
print(f"Connecting to: {db_url}")

if not db_url:
    raise ValueError("DATABASE_URL environment variable is not set!")

try:
    engine = create_engine(db_url)
    df.to_sql('gdp_per_capita', engine, if_exists='replace', index=False)
    print("Data loaded into PostgreSQL successfully")
except Exception as e:
    print(f"ERROR: {e}")