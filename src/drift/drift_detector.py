import numpy as np
from scipy.stats import ks_2samp

from config.settings import CONFIG
from src.drift.psi import PSI
from src.drift.chi_square import ChiSquareDetector


class DriftDetector:

    def detect(self, reference_df, current_df):

        drifted_columns = []
        total_numeric = 0
        drift_count = 0

        column_results = {}

        psi_calculator = PSI()
        chi_detector = ChiSquareDetector()

        numeric_columns = reference_df.select_dtypes(include=np.number).columns

        for column in numeric_columns:

            total_numeric += 1

            reference = reference_df[column].dropna()
            current = current_df[column].dropna()

            # -----------------------------
            # KS-Test
            # -----------------------------
            statistic, p_value = ks_2samp(reference, current)

            # -----------------------------
            # PSI
            # -----------------------------
            psi_score = psi_calculator.calculate(reference, current)

            # -----------------------------
            # Chi-Square
            # -----------------------------
            chi_score, chi_pvalue = chi_detector.calculate(
                reference,
                current
            )

            # -----------------------------
            # Drift Decision
            # -----------------------------
            drift = (
                p_value < CONFIG["drift"]["ks_pvalue_threshold"]
                or psi_score > CONFIG["drift"]["psi_threshold"]
                or chi_pvalue < CONFIG["drift"]["chi_square_pvalue_threshold"]
            )

            if drift:
                drift_count += 1
                drifted_columns.append(column)

            # -----------------------------
            # Store Results
            # -----------------------------
            column_results[column] = {

                "ks_statistic": round(float(statistic), 4),

                "p_value": round(float(p_value), 4),

                "psi": round(float(psi_score), 4),

                "chi_square": round(float(chi_score), 4),

                "chi_pvalue": round(float(chi_pvalue), 4),

                "drift": drift

            }

        # -----------------------------
        # Overall Drift Score
        # -----------------------------
        if total_numeric > 0:
            drift_score = round(drift_count / total_numeric, 2)
        else:
            drift_score = 0.0

        # -----------------------------
        # Drift Severity
        # -----------------------------
        if drift_score == 0:

            severity = "NONE"

        elif drift_score < CONFIG["drift"]["severity"]["low"]:

            severity = "LOW"

        elif drift_score < CONFIG["drift"]["severity"]["medium"]:

            severity = "MEDIUM"

        else:

            severity = "HIGH"

        # -----------------------------
        # Final Output
        # -----------------------------
        return {

            "success": True,

            "dataset_drift": drift_count > 0,

            "drift_score": drift_score,

            "severity": severity,

            "drifted_columns": drifted_columns,

            "column_results": column_results

        }