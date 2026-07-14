import os
import pandas as pd
from sqlalchemy import text

from src.database import engine


class CSVExporter:

    def export_all(self):

        export_folder = "reports/csv"

        os.makedirs(export_folder, exist_ok=True)

        tables = [

            "datasets",

            "validation_results",

            "drift_results",

            "semantic_results",

            "ai_explanations"

        ]

        with engine.connect() as connection:

            for table in tables:

                df = pd.read_sql(
                    text(f"SELECT * FROM {table}"),
                    connection
                )

                df.to_csv(
                    f"{export_folder}/{table}.csv",
                    index=False
                )

        print("\nCSV Export Completed Successfully")