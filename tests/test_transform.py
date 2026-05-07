import pandas as pd
from etl.transform import transform_data

def test_risk_score_bounds():
    df = pd.DataFrame({
        "tenure":[5],
        "MonthlyCharges":[100],
        "TotalCharges":[200],
        "OnlineSecurity":["No"],
        "OnlineBackup":["Yes"],
        "DeviceProtection":["Yes"],
        "TechSupport":["No"],
        "StreamingTV":["Yes"],
        "StreamingMovies":["Yes"],
        "Contract":["Month-to-month"],
        "InternetService":["Fiber optic"]
    })

    result = transform_data(df)
    assert result["churn_risk_score"].iloc[0] <= 100
