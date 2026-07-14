from src.database import SessionLocal
from src.models.dataset import Dataset


class DatasetRepository:

    def __init__(self):
        self.session = SessionLocal()

    def save(self, metadata):

        dataset = Dataset(

            dataset_name=metadata["Dataset"],
            total_rows=metadata["Rows"],
            total_columns=metadata["Columns"]

        )

        self.session.add(dataset)

        self.session.commit()

        # Load generated primary key
        self.session.refresh(dataset)

        # Return dataset_id
        return dataset.dataset_id

    def get_all(self):

        return self.session.query(Dataset).all()

    def get_latest(self):

        return (
            self.session
            .query(Dataset)
            .order_by(Dataset.dataset_id.desc())
            .first()
        )
    def get_by_id(self, dataset_id):
         return (
        self.session
        .query(Dataset)
        .filter(Dataset.dataset_id == dataset_id)
        .first())