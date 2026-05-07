import pandas as pd
from etl.clean import clean_data

def test_totalcharges_conversion():
    df = pd.DataFrame({
        "TotalCharges":["100"," ","50"],
        "Partner":["Yes","No","Yes"],
        "Dependents":["No","Yes","No"],
        "PhoneService":["Yes","No","Yes"],
        "PaperlessBilling":["Yes","No","Yes"],
        "Churn":["No","Yes","No"]
    })

    result = clean_data(df)

    assert result["TotalCharges"].iloc[1] == 0
