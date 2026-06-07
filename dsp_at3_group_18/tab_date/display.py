import streamlit as st
from tab_date.logics_s  import DateColumn

def _initialize_dataset(file_path):
    dataset = DateColumn(file_path)
    dataset.find_date_cols()
    return dataset

def _select_column(dataset):
    return st.selectbox('Which datetime column do you want to explore', dataset.cols_list)

def _display_warning(column_selected):
    st.warning(
        f'WARNING: the selected column "{column_selected}" does not appear to be of datetime data type, '
        f'as a result, some statistics may not be available. These statistics have been flagged as "N/A"',
        icon="⚠️"
    )

def _display_results(dataset):
    _display_date_summary(dataset)
    _display_bar_chart(dataset)
    _display_frequent_values(dataset)

def _display_date_summary(dataset):
    with st.expander("Date Column", expanded=True):
        st.table(dataset.get_summary())

def _display_bar_chart(dataset):
    with st.expander("Bar Chart", expanded=True):
        st.altair_chart(dataset.barchart, use_container_width=True)

def _display_frequent_values(dataset):
    with st.expander("Most Frequent Values", expanded=True):
        st.dataframe(dataset.frequent)

def _display_error():
    st.warning('ERROR: No valid datetime or object column found in dataset', icon="⚠️")



def display_tab_date_content(file_path):
    dataset2 = _initialize_dataset(file_path)

    if dataset2.cols_list is not None:
        column_selected = _select_column(dataset2)
        dataset2.set_data(column_selected)

        if not dataset2.is_of_valid_datetime():
            _display_warning(column_selected)

        _display_results(dataset2)
    else:
        _display_error()