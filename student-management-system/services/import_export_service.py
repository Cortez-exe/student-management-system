import pandas as pd

class ImportExportService:

    @staticmethod
    def import_csv(path):
        df = pd.read_csv(path)
        students = []

        for _, row in df.iterrows():
            try:
                students.append({
                    "id": str(row["id"]),
                    "name": str(row["name"]),
                    "age": int(row["age"]),
                    "course": str(row["course"]),
                    "year": int(row["year"]),
                    "avg": float(row["avg"])
                })
            except:
                continue

        return students

    @staticmethod
    def export_csv(path, data):
        pd.DataFrame(data).to_csv(path, index=False)

    @staticmethod
    def export_excel(path, data):
        pd.DataFrame(data).to_excel(path, index=False)