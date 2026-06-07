import pandas as pd

class Dataset:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.column_list = []
        self.row_count = 0
        self.column_count = 0
        self.duplicate_count = 0
        self.missing_count = 0
        self.numeric_column_count = 0
        self.text_column_count = 0
        self.column_info_table = None
        # Automatically initialize the dataset attributes
        self.initialize_data()

    def initialize_data(self):
        self.load_dataframe()
        self.calculate_columns()
        self.calculate_dimensions()
        self.calculate_duplicates()
        self.calculate_missing_values()
        self.calculate_numeric_columns()
        self.calculate_text_columns()
        self.generate_column_info_table()

    def load_dataframe(self):

        if self.df is not None and not self.df.empty:
            return

        try:
            if hasattr(self.file_path, "read"):
                # If file_path is an UploadedFile object, read from the buffer
                self.df = pd.read_csv(self.file_path)
            else:
                self.df = pd.read_csv(self.file_path)
        except pd.errors.EmptyDataError:
            self.df = pd.DataFrame()

    def is_dataframe_empty(self):
        return self.df is None or self.df.empty

    def calculate_columns(self):
        if not self.is_dataframe_empty():
            self.column_list = self.df.columns.tolist()

    def calculate_dimensions(self):
        if not self.is_dataframe_empty():
            self.row_count, self.column_count = self.df.shape

    def calculate_duplicates(self):
        if not self.is_dataframe_empty():
            self.duplicate_count = self.df.duplicated().sum()

    def calculate_missing_values(self):
        if not self.is_dataframe_empty():
            self.missing_count = self.df.isnull().sum().sum()

    def calculate_numeric_columns(self):
        if not self.is_dataframe_empty():
            self.numeric_column_count = self.df.select_dtypes(include=['float64', 'int64']).shape[1]

    def calculate_text_columns(self):
        if not self.is_dataframe_empty():
            self.text_column_count = self.df.select_dtypes(include=['object']).shape[1]

    def get_head(self, n=5):
        return self.df.head(n) if not self.is_dataframe_empty() else None

    def get_tail(self, n=5):
        return self.df.tail(n) if not self.is_dataframe_empty() else None

    def get_sample(self, n=5):
        return self.df.sample(n) if not self.is_dataframe_empty() else None

    def generate_column_info_table(self):
        if not self.is_dataframe_empty():
            self.column_info_table = pd.DataFrame({
                "Column Name": self.df.columns,
                "Data Type": [str(dtype) for dtype in self.df.dtypes],
                "Memory Usage (Bytes)": self.df.memory_usage(deep=True).values[1:]  # Excluding index memory usage
            })

    def get_summary(self):
        summary_data = {
            "Description": ["Number of Rows", "Number of Columns", "Duplicated Rows", "Missing Values", "Numeric Columns", "Text Columns"],
            "Value": [self.row_count, self.column_count, self.duplicate_count, self.missing_count, self.numeric_column_count, self.text_column_count]
        }
        return pd.DataFrame(summary_data)