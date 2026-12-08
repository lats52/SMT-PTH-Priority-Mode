class ProductionAnalyzer:

    def __init__(self, dataframe):
        self.df = dataframe

    def get_total_models(self):

        return len(self.df)

    def get_most_expensive_model(self):

        max_cost = self.df["Costo USD"].max()

        return self.df[
            self.df["Costo USD"] == max_cost
        ]

    def get_slowest_smt_model(self):

        max_time = self.df["SMT Min/Pc"].max()

        return self.df[
            self.df["SMT Min/Pc"] == max_time
        ]

    def get_slowest_pth_model(self):

        max_time = self.df["PTH Min/Pc"].max()

        return self.df[
            self.df["PTH Min/Pc"] == max_time
        ]

    def count_pth_required(self):

        return len(
            self.df[self.df["PTH"] == "Sí"]
        )

    def count_pth_not_required(self):

        return len(
            self.df[self.df["PTH"] == "No"]
        )