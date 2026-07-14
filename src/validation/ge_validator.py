import pandas as pd


class GEValidator:

    def validate(self, dataframe: pd.DataFrame):

        validation_results = []

        # Rule 1: Dataset should not be empty
        validation_results.append({
            "expectation": "Row Count > 0",
            "success": len(dataframe) > 0
        })

        # Rule 2: Required columns
        expected_columns = [
            "PassengerId",
            "Survived",
            "Pclass",
            "Name",
            "Sex",
            "Age",
            "SibSp",
            "Parch",
            "Ticket",
            "Fare",
            "Cabin",
            "Embarked"
        ]

        validation_results.append({
            "expectation": "Columns Match",
            "success": list(dataframe.columns) == expected_columns
        })

        # Rule 3
        validation_results.append({
            "expectation": "PassengerId Not Null",
            "success": dataframe["PassengerId"].notnull().all()
        })

        # Rule 4
        validation_results.append({
            "expectation": "Survived Not Null",
            "success": dataframe["Survived"].notnull().all()
        })

        # Rule 5
        validation_results.append({
            "expectation": "Pclass Not Null",
            "success": dataframe["Pclass"].notnull().all()
        })

        passed = sum(result["success"] for result in validation_results)

        failed = len(validation_results) - passed

        status = "PASS" if failed == 0 else "FAIL"

        return {
            "status": status,
            "total": len(validation_results),
            "passed": passed,
            "failed": failed,
            "details": validation_results
        }