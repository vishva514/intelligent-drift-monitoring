from langchain_core.prompts import ChatPromptTemplate


class PromptBuilder:

    def build(
        self,
        dataset_name,
        drift_result,
        semantic_result
    ):

        system_prompt = """
You are a Senior Enterprise Data Monitoring Engineer.

Generate a professional monitoring report.

Return ONLY these sections:

1. Executive Summary

2. Root Cause Analysis

3. Business Impact

4. Affected Reports

5. Affected KPIs

6. Risk Level

7. Recommendations

Use professional business English.

Maximum 300 words.
"""

        human_prompt = f"""
Dataset Name:
{dataset_name}

Drift Detected:
{drift_result["drift_detected"]}

Severity:
{drift_result["severity"]}

Drift Score:
{drift_result["drift_score"]}

Drifted Columns:
{', '.join(drift_result["drifted_columns"]) if drift_result["drifted_columns"] else "None"}

Semantic Break:
{semantic_result["semantic_break"]}

Impacted Relationships:
{', '.join(semantic_result["relationships"]) if semantic_result["relationships"] else "None"}

Affected Reports:
Executive Dashboard
Operations Dashboard
Sales Dashboard

Affected KPIs:
Revenue
Average Fare
Passenger Count

Please generate the monitoring report.
"""

        return ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", human_prompt)
            ]
        )