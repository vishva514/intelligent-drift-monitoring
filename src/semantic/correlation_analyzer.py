import pandas as pd


class CorrelationAnalyzer:

    def compare(self, reference_df, current_df):

        reference_corr = reference_df.corr(numeric_only=True)

        current_corr = current_df.corr(numeric_only=True)

        differences = abs(reference_corr - current_corr)

        return {

            "reference": reference_corr,

            "current": current_corr,

            "difference": differences

        }