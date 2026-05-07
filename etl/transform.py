import pandas as pd

SERVICES = [
    "OnlineSecurity","OnlineBackup","DeviceProtection",
    "TechSupport","StreamingTV","StreamingMovies"
]

def tenure_group(tenure: int) -> str:
    if tenure <= 12:
        return "New"
    elif tenure <= 24:
        return "Growing"
    elif tenure <= 48:
        return "Established"
    return "Loyal"

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["tenure_group"] = df["tenure"].apply(tenure_group)
    df["monthly_to_total_ratio"] = df["MonthlyCharges"] / (df["TotalCharges"] + 1)

    df["service_count"] = df[SERVICES].apply(lambda x: (x == "Yes").sum(), axis=1)

    df["is_high_value"] = (
        (df["MonthlyCharges"] > 70) &
        (df["Contract"] != "Month-to-month")
    ).astype(int)

    def risk_score(row):
        score = 0
        if row["Contract"] == "Month-to-month":
            score += 40
        if row["OnlineSecurity"] == "No":
            score += 20
        if row["tenure"] < 12:
            score += 20
        if row["TechSupport"] == "No":
            score += 10
        if row["InternetService"] == "Fiber optic":
            score += 10
        return min(score,100)

    df["churn_risk_score"] = df.apply(risk_score, axis=1)

    return df
