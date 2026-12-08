class DataCleaner:

    def __init__(self, dataframe):
        self.df = dataframe

    def remove_empty_columns(self):
        """
        Elimina columnas 'Unnamed'.
        """

        self.df = self.df.loc[
            :,
            ~self.df.columns.str.contains("^Unnamed")
        ]

        return self.df

    def check_missing_values(self):
        """
        Cuenta valores vacíos por columna.
        """

        return self.df.isnull().sum()

    def find_missing_rows(self):
        """
        Muestra las filas que tienen algún dato faltante.
        """

        return self.df[self.df.isnull().any(axis=1)]

    def check_duplicates(self):
        """
        Cuenta registros duplicados.
        """

        return self.df.duplicated().sum()

    def remove_duplicates(self):
        """
        Elimina duplicados.
        """

        self.df = self.df.drop_duplicates()

        return self.df

    def get_clean_data(self):

        return self.df