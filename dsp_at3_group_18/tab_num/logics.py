import pandas as pd
import altair as alt

class NumericColumn:
    """
    NumericColumn class: Manages a numeric data column, providing statistical analysis
    and visualization tools.
    
    Attributes:
        file_path (str): Path to the uploaded CSV file (optional).
        df (pd.DataFrame): Pandas DataFrame (optional).
        cols_list (list): List of numeric columns in the dataset.
        serie (pd.Series): Series containing data from a selected column.
        n_unique (int): Count of unique values in the series.
        n_missing (int): Count of missing values in the series.
        col_mean (float): Mean of the series values.
        col_std (float): Standard deviation of the series values.
        col_min (float): Minimum value in the series.
        col_max (float): Maximum value in the series.
        col_median (float): Median value in the series.
        n_zeros (int): Count of zeros in the series.
        n_negatives (int): Count of negative values in the series.
        histogram (alt.Chart): Histogram chart for the series.
        frequent (pd.DataFrame): DataFrame of the most frequent values in the series.
    """
    
    def __init__(self, file_path=None, df=None):
        self.file_path = file_path
        self.df = df
        self.cols_list = []
        self.serie = None
        self.n_unique = None
        self.n_missing = None
        self.col_mean = None
        self.col_std = None
        self.col_min = None
        self.col_max = None
        self.col_median = None
        self.n_zeros = None
        self.n_negatives = None
        self.histogram = alt.Chart()
        self.frequent = pd.DataFrame(columns=['value', 'occurrence', 'percentage'])

    def find_num_cols(self):
        if self.file_path is not None:
            self.file_path.seek(0)
            data_df = pd.read_csv(self.file_path, low_memory=False)
        else:
            data_df = self.df.copy()
        
        num_columns = []
        for col in data_df.columns:
            if data_df[col].dtype in ['float64', 'int64']:
                num_columns.append(col)
            elif data_df[col].dtype == 'object':
                temp_series = pd.to_numeric(data_df[col], errors='coerce')
                if not temp_series.isnull().all():
                    data_df[col] = temp_series
                    num_columns.append(col)

        self.df = data_df
        self.cols_list = num_columns

    def set_data(self, col_name):
        self.serie = self.df[col_name]
        self.convert_serie_to_num()
        self.calculate_statistics()
        self.set_histogram()
        self.set_frequent_values()

    def convert_serie_to_num(self):
        self.serie = pd.to_numeric(self.serie, errors='coerce')

    def calculate_statistics(self):
        if not self.is_serie_none():
            self.n_unique = self.serie.nunique()
            self.n_missing = self.serie.isnull().sum()
            self.n_zeros = (self.serie == 0).sum()
            self.n_negatives = (self.serie < 0).sum()
            self.col_mean = self.serie.mean()
            self.col_std = self.serie.std()
            self.col_min = self.serie.min()
            self.col_max = self.serie.max()
            self.col_median = self.serie.median()

    def is_serie_none(self):
        return self.serie is None or self.serie.empty

    def set_histogram(self):
        if not self.is_serie_none():
            data_for_histogram = self.serie.reset_index(drop=True).to_frame('value')
            self.histogram = alt.Chart(data_for_histogram).mark_bar().encode(
                alt.X("value:Q", bin=True),
                y='count()'
            ).interactive()

    def set_frequent_values(self, end=20):
        if not self.is_serie_none():
            value_counts = self.serie.value_counts().head(end).reset_index()
            value_counts.columns = ['value', 'occurrence']
            value_counts['percentage'] = (value_counts['occurrence'] / len(self.serie)) * 100
            
            self.frequent_empty = value_counts.empty
            self.frequent = value_counts.style.format({
                'value': '{:,.0f}',
                'percentage': '{:,.2f}%'
            })

    def get_summary(self):
        data = {
            'Description': [
                'Number of Unique Values', 'Missing Values', 'Zeros Count', 'Negative Values',
                'Mean', 'Standard Deviation', 'Minimum', 'Maximum', 'Median'
            ],
            'Value': [
                self.n_unique, self.n_missing, self.n_zeros, self.n_negatives, 
                f"{self.col_mean:.2f}", f"{self.col_std:.2f}", self.col_min, self.col_max, 
                f"{self.col_median:.2f}"
            ]
        }
        return pd.DataFrame(data)
