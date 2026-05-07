import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from tabulate import tabulate


def segment_customers():
    """
    Create customer risk segments and save outputs.
    """

    output_dir = Path("outputs/segments")
    output_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv("data/telco_churn.csv")

    # Simple risk scoring logic
    df["risk_score"] = (
        (df["Contract"] == "Month-to-month").astype(int) * 40
        + (df["MonthlyCharges"] > 80).astype(int) * 30
        + (df["tenure"] < 12).astype(int) * 30
    )

    def classify(score):
        if score <= 25:
            return "Low Risk"
        elif score <= 50:
            return "Moderate Risk"
        elif score <= 75:
            return "High Risk"
        return "Critical Risk"

    df["risk_segment"] = df["risk_score"].apply(classify)

    summary = df.groupby("risk_segment").agg({
        "customerID": "count",
        "MonthlyCharges": "mean",
        "tenure": "mean"
    }).reset_index()

    summary.columns = [
        "Risk Segment",
        "Customer Count",
        "Avg Monthly Charges",
        "Avg Tenure"
    ]

    print("\nRisk Segment Summary:\n")

    print(tabulate(
        summary,
        headers="keys",
        tablefmt="grid",
        showindex=False
    ))

    # Save CSV
    summary.to_csv(
        output_dir / "risk_segments.csv",
        index=False
    )

    # Plot Segment Distribution
    plt.figure(figsize=(8, 5))

    summary.plot(
        kind="bar",
        x="Risk Segment",
        y="Customer Count",
        legend=False
    )

    plt.title("Customer Risk Segment Distribution")

    plt.tight_layout()

    plt.savefig(
        output_dir / "risk_segment_distribution.png",
        dpi=150
    )

    plt.close()

    print(f"\nOutputs saved to: {output_dir}")


if __name__ == "__main__":
    segment_customers()