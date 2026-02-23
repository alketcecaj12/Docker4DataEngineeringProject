import wbgapi as wb
import wbgapi as wb
import pandas as pd
from sqlalchemy import create_engine
import os

COUNTRIES = ['ALB', 'GRC', 'ITA', 'DNK']
MRV = 12

db_url = os.environ.get('DATABASE_URL')
if not db_url:
    raise ValueError("DATABASE_URL environment variable is not set!")

# Fetch GDP per capita
print("Fetching GDP per capita...")
gdp = wb.data.DataFrame('NY.GDP.PCAP.CD', COUNTRIES, mrv=MRV)
gdp = gdp.stack().reset_index()
gdp.columns = ['country', 'year', 'gdp_per_capita']

# Fetch Gini index
print("Fetching Gini index...")
gini = wb.data.DataFrame('SI.POV.GINI', COUNTRIES, mrv=MRV)
gini = gini.stack().reset_index()
gini.columns = ['country', 'year', 'gini_index']

# Merge into single table
print("Merging datasets...")
df = pd.merge(gdp, gini, on=['country', 'year'], how='left')
df['year'] = df['year'].str.replace('YR', '').astype(int)
print(df)

# Load into PostgreSQL
print("Loading into PostgreSQL...")
engine = create_engine(db_url)
df.to_sql('economic_indicators', engine, if_exists='replace', index=False)
print(f"Done! {len(df)} rows loaded into economic_indicators table.")