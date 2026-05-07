import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from config.settings import DB_CONFIG


def ingest_data() -> pd.DataFrame:
    """
    Load raw churn dataset and optionally push to PostgreSQL staging table.
    Handles missing DB configuration and connection failures gracefully.
    """

    try:
        df = pd.read_csv("data/telco_churn.csv")

        print("\nDataset Loaded Successfully")
        print("-" * 50)
        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")
        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

    except FileNotFoundError:
        print("ERROR: Dataset file not found at data/telco_churn.csv")
        return pd.DataFrame()

    required_keys = ["host", "port", "database", "user", "password"]

    missing_keys = [k for k in required_keys if not DB_CONFIG.get(k)]

    if missing_keys:
        print("\nPostgreSQL configuration missing.")
        print(f"Missing values: {missing_keys}")
        print("Skipping database ingestion.")
        return df

    try:
        connection_url = (
            f"postgresql+psycopg2://"
            f"{DB_CONFIG['user']}:{DB_CONFIG['password']}@"
            f"{DB_CONFIG['host']}:{DB_CONFIG['port']}/"
            f"{DB_CONFIG['database']}"
        )

        engine = create_engine(connection_url)

        df.to_sql(
            "raw_churn",
            engine,
            schema="staging",
            if_exists="replace",
            index=False
        )

        print("\nRaw data loaded into staging.raw_churn successfully.")

    except SQLAlchemyError as db_error:
        print("\nDatabase connection failed.")
        print(f"Reason: {db_error}")
        print("Continuing without database load.")

    except Exception as e:
        print("\nUnexpected error during ingestion.")
        print(f"Reason: {e}")

    return df


if __name__ == "__main__":
    ingest_data()