from datetime import datetime


class DatasetMetadata:

    @staticmethod
    def generate(df, filename):

        metadata = {

            "Dataset": filename,

            "Rows": df.shape[0],

            "Columns": df.shape[1],

            "Column Names": list(df.columns),

            "Ingestion Time": datetime.now()

        }

        return metadata