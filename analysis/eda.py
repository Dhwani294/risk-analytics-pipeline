import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

sns.set_style("whitegrid")


def run_eda():
    """
    Run exploratory data analysis and save charts.
    """

    output_dir = Path("outputs/eda")
    output_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv("data/telco_churn.csv")

    # -----------------------------
    # Churn Rate Pie Chart
    # -----------------------------
    plt.figure(figsize=(6, 6))

    df["Churn"].value_counts().plot.pie(
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Overall Churn Rate")
    plt.ylabel("")

    plt.tight_layout()

    plt.savefig(
        output_dir / "churn_rate_overall.png",
        dpi=150
    )

    plt.close()

    # -----------------------------
    # Churn by Contract
    # -----------------------------
    plt.figure(figsize=(8, 5))

    sns.countplot(
        data=df,
        x="Contract",
        hue="Churn"
    )

    plt.title("Churn by Contract Type")

    plt.xticks(rotation=10)

    plt.tight_layout()

    plt.savefig(
        output_dir / "churn_by_contract.png",
        dpi=150
    )

    plt.close()

    # -----------------------------
    # Monthly Charges Distribution
    # -----------------------------
    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x="MonthlyCharges",
        hue="Churn",
        kde=True,
        bins=20
    )

    plt.title("Monthly Charges Distribution")

    plt.tight_layout()

    plt.savefig(
        output_dir / "monthly_charges_distribution.png",
        dpi=150
    )

    plt.close()

    print("\nEDA completed successfully.")
    print(f"Charts saved to: {output_dir}")


if __name__ == "__main__":
    run_eda()