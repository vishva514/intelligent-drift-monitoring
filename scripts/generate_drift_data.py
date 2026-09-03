import pandas as pd
import numpy as np
import sys

REFERENCE = "data/raw/reference/titanic_reference.csv"
OUTPUT = "data/raw/current/titanic_current.csv"


def generate_normal():
    """
    Restore current data from the reference dataset.
    This gives us a no-drift baseline.
    """
    df = pd.read_csv(REFERENCE)
    df.to_csv(OUTPUT, index=False)
    print("Normal dataset created.")


def generate_mild_drift():
    """
    Introduce controlled, moderate distribution changes.
    """

    df = pd.read_csv(REFERENCE)

    np.random.seed(42)

    # -----------------------------------------
    # 1. Age: moderate upward shift
    # -----------------------------------------
    age_mask = df["Age"].notna()
    df.loc[age_mask, "Age"] = (
        df.loc[age_mask, "Age"] + np.random.normal(5, 2, age_mask.sum())
    ).clip(0, 80)

    # -----------------------------------------
    # 2. Fare: moderate increase
    # -----------------------------------------
    df["Fare"] = df["Fare"] * np.random.normal(
        loc=1.20,
        scale=0.05,
        size=len(df)
    )

    # -----------------------------------------
    # 3. Pclass: small distribution change
    # -----------------------------------------
    mask = np.random.random(len(df)) < 0.10

    df.loc[mask, "Pclass"] = np.random.choice(
        [1, 2, 3],
        size=mask.sum(),
        p=[0.55, 0.30, 0.15]
    )

    df.to_csv(OUTPUT, index=False)

    print("Mild drift dataset created.")


def generate_major_drift():
    """
    Introduce strong distribution changes.
    """

    df = pd.read_csv(REFERENCE)

    np.random.seed(123)

    # -----------------------------------------
    # 1. Age: strong shift
    # -----------------------------------------
    age_mask = df["Age"].notna()

    df.loc[age_mask, "Age"] = (
        df.loc[age_mask, "Age"] + 20
    ).clip(1, 85)

    # -----------------------------------------
    # 2. Fare: strong increase
    # -----------------------------------------
    df["Fare"] = df["Fare"] * 2.5

    # -----------------------------------------
    # 3. Pclass: heavily shifted
    # -----------------------------------------
    df["Pclass"] = np.random.choice(
        [1, 2, 3],
        size=len(df),
        p=[0.75, 0.20, 0.05]
    )

    # -----------------------------------------
    # 4. Sex: strong categorical shift
    # -----------------------------------------
    df["Sex"] = np.random.choice(
        ["male", "female"],
        size=len(df),
        p=[0.80, 0.20]
    )

    # -----------------------------------------
    # 5. Embarked: strong categorical shift
    # -----------------------------------------
    df["Embarked"] = np.random.choice(
        ["S", "C", "Q"],
        size=len(df),
        p=[0.10, 0.80, 0.10]
    )

    df.to_csv(OUTPUT, index=False)

    print("Major drift dataset created.")


def restore_backup():
    """
    Restore the original current dataset.
    """

    import shutil

    BACKUP = "data/raw/current/titanic_current_backup.csv"

    shutil.copy2(BACKUP, OUTPUT)

    print("Original current dataset restored.")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print(
            "Usage:\n"
            "  python generate_drift_data.py normal\n"
            "  python generate_drift_data.py mild\n"
            "  python generate_drift_data.py major\n"
            "  python generate_drift_data.py restore"
        )
        sys.exit(1)

    scenario = sys.argv[1].lower()

    if scenario == "normal":
        generate_normal()

    elif scenario == "mild":
        generate_mild_drift()

    elif scenario == "major":
        generate_major_drift()

    elif scenario == "restore":
        restore_backup()

    else:
        print(f"Unknown scenario: {scenario}")
        sys.exit(1)
