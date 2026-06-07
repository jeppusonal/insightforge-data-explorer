import pandas as pd
import altair as alt


class TextColumn:
    def __init__(self, file_path=None, df=None):
        self._initialize_file_path(file_path)
        self._initialize_dataframe(df)
        self._initialize_attributes()
        self._initialize_visualization()

    def _initialize_file_path(self, file_path):
        self.file_path = file_path

    def _initialize_dataframe(self, df):
        self.df = df

    def _initialize_attributes(self):
        self._initialize_series_attributes()
        self._initialize_stat_attributes()

    def _initialize_series_attributes(self):
        self.cols_list = []
        self.serie = None

    def _initialize_stat_attributes(self):
        self._init_basic_stats()
        self._init_character_stats()

    def _init_basic_stats(self):
        self.n_unique = None
        self.n_missing = None
        self.n_empty = None
        self.n_mode = None

    def _init_character_stats(self):
        self.n_space = None
        self.n_lower = None
        self.n_upper = None
        self.n_alpha = None
        self.n_digit = None


    def _initialize_visualization(self):
        self.barchart = alt.Chart()
        self.frequent = pd.DataFrame(columns=['value', 'occurrence', 'percentage'])

    def _load_data_from_file(self):
        self.file_path.seek(0)
        return pd.read_csv(self.file_path)

    def _identify_text_columns(self, data):
        text_columns = []
        for col in data.columns:
            if self._is_text_column(data, col):
                text_columns.append(col)
        return text_columns

    def _is_text_column(self, data, col):
        try:
            return data[col].dtype == 'object'
        except Exception as e:
            print(f"Error processing column {col}: {str(e)}")
            return False

    def _set_text_column_data(self, data, text_columns):
        if text_columns:
            self.df = data
            self.cols_list = text_columns
        else:
            print('No Text Columns found')

    def _initialize_series(self, col_name):
        self.serie = self.df[col_name]

    def _is_series_valid(self):
        return isinstance(self.serie, pd.Series)

    def _analyze_text_data(self):
        self.convert_serie_to_text()
        self._calculate_basic_text_stats()
        self._calculate_character_stats()
        self.set_barchart()
        self.set_frequent()

    def _calculate_basic_text_stats(self):
        self.set_unique()
        self.set_missing()
        self.set_empty()
        self.set_mode()

    def _calculate_character_stats(self):
        self.set_whitespace()
        self.set_lowercase()
        self.set_uppercase()
        self.set_alphabet()
        self.set_digit()




    def find_text_cols(self):
        if self.file_path is not None:
            data = self._load_data_from_file()
            text_columns = self._identify_text_columns(data)
            self._set_text_column_data(data, text_columns)
        else:
            print('No file path provided')

    def set_data(self, col_name):
        if col_name in self.cols_list:
            self._initialize_series(col_name)
            if self._is_series_valid():
                self._analyze_text_data()
            else:
                self.serie = None

    def convert_serie_to_text(self):
        self.serie = self._convert_to_string(self.serie)

    def _convert_to_string(self, series):
        return series.astype(str)

    def is_serie_none(self):
        return self._check_if_none(self.serie)

    def _check_if_none(self, value):
        return value is None

    def set_unique(self):
        self.n_unique = self._calculate_unique()

    def _calculate_unique(self):
        return self.serie.nunique()

    def set_missing(self):
        if not self.is_serie_none():
            self.n_missing = self._calculate_missing()

    def _calculate_missing(self):
        n_missing_nan = self.serie.isna().sum()
        n_missing_nan_str = self.serie.apply(lambda x: x == 'nan').sum()
        return n_missing_nan + n_missing_nan_str

    def set_empty(self):
        self.n_empty = self._calculate_empty() if self.serie is not None else 0

    def _calculate_empty(self):
        return len(self.serie[self.serie.str.strip() == ''])

    def set_mode(self):
        self.n_mode = self._calculate_mode()

    def _calculate_mode(self):
        return self.serie.mode().iloc[0]

    def set_whitespace(self):
        self.n_space = self._calculate_whitespace()

    def _calculate_whitespace(self):
        return len(self.serie[self.serie.str.isspace()])

    def set_lowercase(self):
        if not self.is_serie_none():
            self.n_lower = self._calculate_lowercase()

    def _calculate_lowercase(self):
        return self.serie[self.serie.str.islower()].count()

    def set_uppercase(self):
        if not self.is_serie_none():
            self.n_upper = self._calculate_uppercase()

    def _calculate_uppercase(self):
        return self.serie[self.serie.str.isupper()].count()

    def set_alphabet(self):
        self.n_alpha = self._calculate_alphabet()

    def _calculate_alphabet(self):
        return len(self.serie[self.serie.str.isalpha()])

    def set_digit(self):
        self.n_digit = self._calculate_digit()

    def _calculate_digit(self):
        return len(self.serie[self.serie.str.isdigit()])


    def set_barchart(self):
        value_counts = self._prepare_value_counts()
        zoom = self._create_zoom_selection()
        self.barchart = self._create_bar_chart(value_counts, zoom)

    def _prepare_value_counts(self):
        value_counts = self.serie.value_counts().reset_index()
        value_counts.columns = ['value', 'occurrence']
        return value_counts

    def _create_zoom_selection(self):
        return alt.selection_interval(bind='scales', encodings=['x'])

    def _create_bar_chart(self, value_counts, zoom):
        return alt.Chart(value_counts).mark_bar().encode(
            y='occurrence:Q',
            x=alt.Y('value:N', sort='-x')
        ).properties(
            width=600  
        ).add_selection(zoom).transform_filter(zoom)


    def set_frequent(self, end=20):
        self.serie.dropna(inplace=True)
        value_counts = self._calculate_value_counts()
        total = self._calculate_total()
        value_counts = self._add_percentage(value_counts, total)
        self.frequent = self._select_top_frequent(value_counts, end)

    def _calculate_value_counts(self):
        value_counts = self.serie.value_counts().reset_index()
        value_counts.columns = ['value', 'occurrence']
        return value_counts

    def _calculate_total(self):
        return len(self.serie)

    def _add_percentage(self, value_counts, total):
        value_counts['percentage'] = (value_counts['occurrence'] / total) * 100
        return value_counts

    def _select_top_frequent(self, value_counts, end):
        return value_counts.head(end)


    def get_summary(self):
        descriptions = self._get_summary_descriptions()
        values = self._get_summary_values()
        return self._create_summary_dataframe(descriptions, values)

    def _get_summary_descriptions(self):
        return [
            'Number of Unique Values', 
            'Number of Rows with Missing Values', 
            'Number of Empty Rows',
            'Mode Value', 
            'Number of Rows with Only Whitespace', 
            'Number of Rows with Only Lowercases',
            'Number of Rows with Only Uppercases', 
            'Number of Rows with Only Alphabet',
            'Number of Rows with Only Digit'
        ]

    def _get_summary_values(self):
        return [
            self.n_unique, 
            self.n_missing, 
            self.n_empty, 
            self.n_mode, 
            self.n_space, 
            self.n_lower,
            self.n_upper, 
            self.n_alpha, 
            self.n_digit
        ]

    def _create_summary_dataframe(self, descriptions, values):
        return pd.DataFrame({
            'Description': descriptions,
            'Value': values
        })

