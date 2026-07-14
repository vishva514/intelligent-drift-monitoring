import pandas as pd


class ValidationService:

    def validate(self, dataframe: pd.DataFrame):

        results = []

        # Dataset should not be empty
        results.append({
            "rule": "Dataset Not Empty",
            "success": len(dataframe) > 0
        })

        # Duplicate rows
        results.append({
            "rule": "No Duplicate Rows",
            "success": dataframe.duplicated().sum() == 0
        })

        # Null percentage
        null_percentage = (
            dataframe.isnull().sum().sum()
            / (len(dataframe) * len(dataframe.columns))
        ) * 100

        results.append({
            "rule": "Null Percentage < 30%",
            "success": null_percentage < 30
        })

        passed = sum(r["success"] for r in results)
        failed = len(results) - passed

        return {

            "status": "PASS" if failed == 0 else "FAIL",

            "total": len(results),

            "passed": int(passed),

            "failed": int(failed),

            "null_percentage": round(null_percentage, 2),

            "details": results

        }