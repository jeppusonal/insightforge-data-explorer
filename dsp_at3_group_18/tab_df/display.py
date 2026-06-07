import streamlit as st
from tab_df.logics import Dataset

def display_tab_df_content(file_path):
    # Initialize Dataset and check for data
    dataset = Dataset(file_path)
    
    if not dataset.df or dataset.df.empty:
        st.warning("No data available. Please upload a valid dataset.")
        return

    # Display dataset summary
    with st.expander("Dataset Summary", expanded=True):
        summary = dataset.get_summary()
        st.table(summary)

    # Show column details: types and memory usage
    with st.expander("Columns Information", expanded=True):
        columns_info = dataset.table
        st.table(columns_info)

    # Section for exploring data with dynamic display options
    with st.expander("Explore Data", expanded=True):
        row_count = st.slider("Select number of rows to display", min_value=5, max_value=50, value=5)
        display_option = st.radio("Display rows by:", ["Top (head)", "Bottom (tail)", "Random sample"])

        # Display selected rows based on user choice
        if display_option == "Top (head)":
            st.dataframe(dataset.get_head(row_count))
        elif display_option == "Bottom (tail)":
            st.dataframe(dataset.get_tail(row_count))
        elif display_option == "Random sample":
            st.dataframe(dataset.get_sample(row_count))
