import streamlit as st
from tab_num.logics import NumericColumn

def display_numeric_content(file_path=None, df=None):
    # Initialize NumericColumn instance and identify numeric columns
    numeric_col = NumericColumn(file_path=file_path, df=df)
    numeric_col.find_num_cols()
    
    # Check if any numeric columns are found
    if not numeric_col.cols_list:
        st.warning("No numeric columns found.")
        return
    
    # Dropdown for selecting a numeric column
    selected_column = st.selectbox("Select a Numeric Column", numeric_col.cols_list)
    
    if selected_column:
        # Set the selected column for analysis
        numeric_col.set_data(selected_column)
        
        # Display summary of the selected column
        with st.expander("Column Summary", expanded=True):
            summary_data = numeric_col.get_summary()
            if not summary_data.empty:
                st.table(summary_data)
            else:
                st.info("No data available for summary.")
        
        # Display histogram of the selected column
        with st.expander("Histogram", expanded=True):
            if numeric_col.histogram:
                st.altair_chart(numeric_col.histogram)
            else:
                st.info("No histogram available for this column.")
        
        # Display most frequent values for the selected column
        with st.expander("Most Frequent Values", expanded=True):
            if not numeric_col.frequent_empty:
                st.write(numeric_col.frequent)
            else:
                st.info("No frequent values to display.")
