from config.settings import CONFIG
from src.semantic.correlation_analyzer import CorrelationAnalyzer


class SemanticDetector:

    def __init__(self):

        self.analyzer = CorrelationAnalyzer()

    def detect(self, reference_df, current_df):

        result = self.analyzer.compare(
            reference_df,
            current_df
        )

        reference_corr = result["reference"]
        current_corr = result["current"]
        difference = result["difference"]

        threshold = CONFIG["monitoring"]["semantic_threshold"]

        impacted_relationships = []

        for column1 in difference.columns:

            for column2 in difference.columns:

                if column1 >= column2:
                    continue

                diff = float(difference.loc[column1, column2])

                if diff >= threshold:

                    impacted_relationships.append({

                        "relationship": f"{column1} ↔ {column2}",

                        "reference": round(
                            float(reference_corr.loc[column1, column2]), 4
                        ),

                        "current": round(
                            float(current_corr.loc[column1, column2]), 4
                        ),

                        "difference": round(diff, 4)

                    })

        semantic_break = len(impacted_relationships) > 0

        return {

            "semantic_break": semantic_break,

            "total_impacts": len(impacted_relationships),

            "relationships": impacted_relationships

        }