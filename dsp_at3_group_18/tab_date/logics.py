import pandas as pd
import altair as alt
from datetime import datetime

class DateColumn:
    
    def __init__(self, file_path=None, df=None):
        self._init_file_path(file_path)
        self._init_dataframe(df)
        self._init_attributes()
        self._init_visualization()
        self._init_column_list()
        self.find_date_cols()

    def _init_file_path(self, file_path):
        self.file_path = file_path

    def _init_dataframe(self, df):
        self.df = df

    def _init_attributes(self):
        self._init_series_attributes()
        self._init_basic_stats_attributes()
        self._init_date_stats_attributes()

    def _init_series_attributes(self):
        self.serie = None

    def _init_basic_stats_attributes(self):
        self.n_unique = None
        self.n_missing = None
        self.col_min = None
        self.col_max = None

    def _init_date_stats_attributes(self):
        self.n_weekend = None
        self.n_weekday = None
        self.n_future = None
        self.n_empty_1900 = None
        self.n_empty_1970 = None


    def _init_visualization(self):
        self.barchart = alt.Chart()
        self.frequent = pd.DataFrame(columns=['value', 'occurrence', 'percentage'])

    def _init_column_list(self):
        self.cols_list = []

    def _load_dataframe(self):
        self.file_path.seek(0)
        return pd.read_csv(self.file_path, low_memory=False)

    def _extract_date_columns(self, df):
        date_cols = []
        for col in df.columns:
            if df[col].dtype == 'object' and self._try_convert_to_datetime(df, col):
                date_cols.append(col)
        return date_cols

    def _try_convert_to_datetime(self, df, col):
        try:
            df[col] = pd.to_datetime(df[col], format='mixed')
            return True
        except ValueError:
            return False

    def _get_object_columns(self, df):
        return [col for col in df.columns if df[col].dtype == 'object']
    
    def _initialize_serie(self, col_name):
        try:
            self.serie = self.df[col_name]
            return True
        except KeyError:
            return False

    def _convert_and_check_serie(self):
        self.convert_serie_to_date()
        if self.is_serie_none():
            self.serie = self.df[self.serie.name]

    def _perform_analysis(self):
        self._analyze_basic_stats()
        self._analyze_date_stats()
        self._analyze_visualizations()

    def _analyze_basic_stats(self):
        self.set_unique()
        self.set_missing()
        self.set_min()
        self.set_max()

    def _analyze_date_stats(self):
        self.set_weekend()
        self.set_weekday()
        self.set_future()
        self.set_empty_1900()
        self.set_empty_1970()

    def _analyze_visualizations(self):
        self.set_barchart()
        self.set_frequent()

    def _check_datetime_conversion(self, series):
        try:
            pd.to_datetime(series)
            return True
        except (ValueError, TypeError):
            return False

    def _attempt_datetime_conversion(self, series):
        try:
            return pd.to_datetime(series)
        except ValueError:
            return None

    def _is_none_or_empty(self, series):
        return series is None or series.empty

    def _calculate_max(self, series):
        try:
            return series.max()
        except:
            return 'N/A'

    def _calculate_min(self, series):
        try:
            return series.min()
        except:
            return 'N/A'
    
    def _count_weekend_days(self, series):
        try:
            df = pd.DataFrame({'date_column': series})
            df['day_of_week'] = df['date_column'].dt.dayofweek
            return len(df[df['day_of_week'].isin([5, 6])])
        except:
            return 'N/A'

    def _count_weekday_days(self, series):
        try:
            df = pd.DataFrame({'date_column': series})
            df['day_of_week'] = df['date_column'].dt.dayofweek
            return len(df[df['day_of_week'].isin([0, 1, 2, 3, 4])])
        except:
            return 'N/A'

    def _count_future_dates(self, series):
        try:
            df = pd.DataFrame({'date_column': series})
            return len(df[df['date_column'] > datetime.now()])
        except:
            return 'N/A'
        
    def _count_empty_1900_dates(self, series):
        try:
            df = pd.DataFrame({'date_column': series})
            return len(df[df['date_column'] == pd.to_datetime('1900-01-01')])
        except:
            return 'N/A'

    def _count_empty_1970_dates(self, series):
        try:
            df = pd.DataFrame({'date_column': series})
            return len(df[df['date_column'] == pd.to_datetime('1970-01-01')])
        except:
            return 'N/A'
        
    def _create_barchart(self, series, axis):
        try:
            df = pd.DataFrame({axis: series})
            df2 = df.groupby(axis).size().reset_index(name='number_of_records')
            return alt.Chart(df2).mark_bar().encode(x=axis, y="number_of_records")
        except:
            return alt.Chart()
        
    def _calculate_frequent_values(self, series, end):
        try:
            df = pd.DataFrame({'value': series})
            df2 = self._get_occurrence_dataframe(df)
            total_count = self._calculate_total_count(df2)
            df2 = self._calculate_percentage(df2, total_count)
            df2 = self._sort_by_percentage(df2)
            return df2.head(end)
        except:
            return pd.DataFrame(columns=['value', 'occurrance', 'percentage'])

    def _get_occurrence_dataframe(self, df):
        return df.groupby('value').size().reset_index(name='occurrance')

    def _calculate_total_count(self, df):
        return df['occurrance'].sum()

    def _calculate_percentage(self, df, total_count):
        df['percentage'] = df['occurrance'] / total_count
        return df

    def _sort_by_percentage(self, df):
        return df.sort_values(by='percentage', ascending=False)

    def _get_summary_descriptions(self):
        return [
            "Number of Unique Values",
            "Number of Rows with Missing Values",
            "Number of Weekend Dates",
            "Number of Weekday Dates",
            "Number of Dates in the Future",
            "Number of Rows with 1900-01-01",
            "Number of Rows with 1970-01-01",
            "Minimum Value",
            "Maximum Value"
        ]

    def _get_summary_values(self):
        return (
            self._get_basic_stats_values() +
            self._get_date_stats_values() +
            self._get_min_max_values()
        )

    def _get_basic_stats_values(self):
        return [self.n_unique, self.n_missing]

    def _get_date_stats_values(self):
        return [
            self.n_weekend,
            self.n_weekday,
            self.n_future,
            self.n_empty_1900,
            self.n_empty_1970
        ]

    def _get_min_max_values(self):
        return [self.col_min, self.col_max]



    # Main Functions
    def find_date_cols(self):
        if self.file_path is not None:
            data_df = self._load_dataframe()
        else:
            data_df = self.df

        date_columns = self._extract_date_columns(data_df)

        if not date_columns:
            date_columns = self._get_object_columns(data_df)

        self.df = data_df
        self.cols_list = date_columns


    def set_data(self, col_name):
        if self._initialize_serie(col_name):
            self._convert_and_check_serie()
            self._perform_analysis()
        else:
            self.cols_list = None

    def is_of_valid_datetime(self):
        return self._check_datetime_conversion(self.serie)
    
    def convert_serie_to_date(self):
        self.serie = self._attempt_datetime_conversion(self.serie)

    def is_serie_none(self):
        return self._is_none_or_empty(self.serie)

    def set_unique(self):
        self.n_unique = self.serie.nunique()

    def set_missing(self):
        self.n_missing = self.serie.isnull().sum()
        
    def set_min(self):
        if self.is_serie_none():
            self.col_min = 'N/A'
        else:
            self.col_min = self._calculate_min(self.serie)

    def set_max(self):
        if self.is_serie_none():
            self.col_max = 'N/A'
        else:
            self.col_max = self._calculate_max(self.serie)

    def set_weekend(self):
        if self.is_serie_none():
            self.n_weekend = 'N/A'
        else:
            self.n_weekend = self._count_weekend_days(self.serie)

    def set_weekday(self):
        if self.is_serie_none():
            self.n_weekday = 'N/A'
        else:
            self.n_weekday = self._count_weekday_days(self.serie)

    def set_future(self):
        if self.is_serie_none():
            self.n_future = 'N/A'
        else:
            self.n_future = self._count_future_dates(self.serie)

    def set_empty_1900(self):
        if self.is_serie_none() or not self.is_of_valid_datetime():
            self.n_empty_1900 = 'N/A'
        else:
            self.n_empty_1900 = self._count_empty_1900_dates(self.serie)

    def set_empty_1970(self):
        if self.is_serie_none() or not self.is_of_valid_datetime():
            self.n_empty_1970 = 'N/A'
        else:
            self.n_empty_1970 = self._count_empty_1970_dates(self.serie)

    def set_barchart(self):  
        axis = "date" if self.is_of_valid_datetime() else "value"
        self.barchart = self._create_barchart(self.serie, axis)
      
    def set_frequent(self, end=20):
        self.frequent = self._calculate_frequent_values(self.serie, end)

    def get_summary(self):
        descriptions = self._get_summary_descriptions()
        values = self._get_summary_values()
        summary_data = {"Description": descriptions, "Value": values}
        return pd.DataFrame(summary_data)