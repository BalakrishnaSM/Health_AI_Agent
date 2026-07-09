from pathlib import Path
import pandas as pd


class ProjectDataLoader:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def load_workbook(self):
        """Load all sheets from an Excel workbook."""
        try:
            sheets = pd.read_excel(
                self.file_path,
                sheet_name=None,
                engine="openpyxl"
            )
            return sheets

        except Exception as e:
            raise Exception(f"Failed to load {self.file_path}: {e}")

    def list_sheets(self):
        sheets = self.load_workbook()
        return list(sheets.keys())