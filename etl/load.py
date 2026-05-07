from sqlalchemy import create_engine
import pandas as pd
from config.settings import DB_CONFIG

def load_data(df: pd.DataFrame):
    engine = create_engine(
        f"postgresql+psycopg2://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    )

    df.to_sql("churn_features", engine, schema="analytics", if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows")
