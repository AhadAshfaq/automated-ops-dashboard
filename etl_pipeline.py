import pandas as pd
from sqlalchemy import create_engine
import time

def extract_data(file_path):
    print(f"Extracting data from {file_path}...")
    df = pd.read_csv(file_path)
    return df

def transform_data(df):
    print("Transforming and cleaning data...")
    # 1. Rename columns to be database-friendly (lowercase, underscores)
    df.columns = ['datetime', 'megawatts']
    
    # 2. Convert string dates to actual datetime objects
    df['datetime'] = pd.to_datetime(df['datetime'])
    
    # 3. Handle any missing values (forward fill is standard for time-series)
    df = df.ffill()
    
    # 4. Extract operational features for the BI dashboard
    df['year'] = df['datetime'].dt.year
    df['month'] = df['datetime'].dt.month
    df['hour'] = df['datetime'].dt.hour
    df['day_of_week'] = df['datetime'].dt.day_name()
    
    # 5. Sort chronologically
    df = df.sort_values('datetime').reset_index(drop=True)
    return df

def load_data(df, table_name, db_url):
    print(f"Loading data into PostgreSQL table: '{table_name}'...")
    # Create the database connection engine
    engine = create_engine(db_url)
    
    # Push the dataframe directly to the SQL database
    # if_exists='replace' ensures we overwrite old data on new runs
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print("Data loaded successfully!")

if __name__ == "__main__":
    start_time = time.time()
    
    # Configuration
    CSV_FILE = 'data/AEP_hourly.csv' # Make sure this matches your downloaded filename
    TABLE_NAME = 'hourly_consumption'
    
    # PostgreSQL connection string: postgresql://user:password@localhost:port/database_name
    DB_URL = 'postgresql://admin:admin@localhost:5433/energy_data'
    
    # Run Pipeline
    raw_data = extract_data(CSV_FILE)
    clean_data = transform_data(raw_data)
    load_data(clean_data, TABLE_NAME, DB_URL)
    
    print(f"ETL Pipeline completed in {round(time.time() - start_time, 2)} seconds.")