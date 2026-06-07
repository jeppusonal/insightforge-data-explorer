import streamlit as st
from tab_text.logics_s import TextColumn


def display_tab_text_content(file_path=None, df=None):
    text_column = TextColumn(file_path=file_path, df=df)
    text_column.find_text_cols()

    if not text_column.cols_list:
        st.error('No text columns available')
    else:
        text_cols_list = _filter_text_columns(text_column)
        
        if not text_cols_list:
            st.error('No text columns available')
        else:
            selected_text_column = st.selectbox('Which text column do you want to explore', text_cols_list)
            _display_column_analysis(text_column, selected_text_column)

def _filter_text_columns(text_column):
    return [col for col in text_column.cols_list if text_column.df[col].dtype == 'object']

def _display_column_analysis(text_column, selected_text_column):
    if selected_text_column:
        text_column.set_data(selected_text_column)
        _display_summary(text_column)
        _display_barchart(text_column)
        _display_frequent_values(text_column)

def _display_summary(text_column):
    with st.expander('Text Column', expanded=True):
        summary = text_column.get_summary()
        if summary is not None:
            st.table(summary)
        else:
            st.write('No summary table to display')

def _display_barchart(text_column):
    with st.expander('Bar Chart', expanded=True):
        if text_column.barchart:
            st.altair_chart(text_column.barchart, use_container_width=True)
        else:
            st.write('No Bar Chart')

def _display_frequent_values(text_column):
    with st.expander('Most Frequent Values', expanded=True):
        frequent = text_column.frequent
        if not frequent.empty:
            st.table(frequent)
        else:
            st.write('No frequency table to display')

