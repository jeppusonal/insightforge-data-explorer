import streamlit as st
import pandas as pd
import sys
import os
from pathlib import Path

# Helper function to set Python path
def set_python_path():
    current_dir = os.path.dirname(__file__)
    parent_dir = str(Path(current_dir).resolve().parents[0])
    sys.path.append(parent_dir)

# Initialize Python path
set_python_path()

# Import custom functions
from tab_df.display import display_tab_df_content
from tab_num.display import display_tab_num_content
from tab_text.display import display_tab_text_content
from tab_date.display import display_tab_date_content

# Configure Streamlit app
def configure_streamlit():
    st.set_page_config(
        page_title="CSV Explorer",
        page_icon=None,
        layout="centered",
        initial_sidebar_state="collapsed",
    )

# Initialize session state variables
def init_session_state():
    if "file_path" not in st.session_state:
        st.session_state.file_path = None
    if "df" not in st.session_state:
        st.session_state.df = None
    if "dataset" not in st.session_state:
        st.session_state.dataset = None
    if "selected_num_col" not in st.session_state:
        st.session_state.selected_num_col = None
    if "num_column" not in st.session_state:
        st.session_state.num_column = None
    if "selected_text_col" not in st.session_state:
        st.session_state.selected_text_col = None
    if "text_column" not in st.session_state:
        st.session_state.text_column = None
    if "selected_date_col" not in st.session_state:
        st.session_state.selected_date_col = None
    if "date_column" not in st.session_state:
        st.session_state.date_column = None

# Display the main interface
def main():
    configure_streamlit()
    init_session_state()
    
    # Title and description
    st.title("CSV Explorer")
    with st.expander("ℹ️ - Streamlit application for performing data exploration on a CSV", expanded=True):
        st.session_state.file_path = st.file_uploader("Choose a CSV file")
    
    # Check if a file is uploaded
    if st.session_state.file_path:
        display_tabs()

# Function to display different tabs
def display_tabs():
    tabs = st.tabs(["DataFrame", "Numeric Serie", "Text Serie", "Datetime Serie"])
    tab_names = ["DataFrame", "Numeric Serie", "Text Serie", "Datetime Serie"]
    tab_functions = [
        display_tab_df_content,
        display_tab_num_content,
        display_tab_text_content,
        display_tab_date_content,
    ]
    
    for tab, tab_name, tab_function in zip(tabs, tab_names, tab_functions):
        with tab:
            tab_function(file_path=st.session_state.file_path)

if __name__ == "__main__":
    main()
