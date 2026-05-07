import pandas as pd

YES_NO_COLS = ["Partner","Dependents","PhoneService","PaperlessBilling","Churn"]

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)

    for col in YES_NO_COLS:
        df[col] = df[col].map({"Yes":1,"No":0})

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    return df
