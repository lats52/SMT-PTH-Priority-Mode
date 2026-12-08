import pandas as pd


class DataLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load_master_data(self):

        master_df = pd.read_excel(
            self.file_path,
            sheet_name=0
        )

        return master_df

    def load_weekly_plan(self):

        weekly_df = pd.read_excel(
            self.file_path,
            sheet_name=2
        )

        return weekly_df