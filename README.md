# Data Series Explorer Web App

## Authors
Group 18
Sonal Suhas Rao
Ketanjeet Singh
Shweta Singhroha
Gopal Velivela

## Description

This application is supposed to be a data explorer, through which users can upload and analyze CSV datasets by means of an intuitive web interface. It offers in-depth statistics regarding DataFrames, numerical and textual data, and date-time information.
During the development process of this application, we faced many challenges regarding version control with multiple collaborators, performing adequate data validation for error handling, and creating interactive visualizations, given that they must be both clear and engaging.

The addition of predictive analytics, its integration with more sources, and personalization options at an advanced level are yet to come for the platform. Additionally, some of its future features on the roadmap include the addition of predictive analytics to the platform, integration with more sources, and advanced personalization options for visualizations.

## Installation Instructions

Following is the step-by-step process to be followed for installing the development environment:

1. Python 3.9 should be installed on the machine.

2. Clone the repository into the local machine.

3. Go into the project directory and run `pip install -r requirements.txt` to install the required packages.
Below is the major package used on this project:

Streamlit: Streamlit is an open source Python library to quickly build, share and deploy web apps. This library is used in the project for the web application framework.
Pandas: Data manipulation is done using pandas.
Altair: Altair shall be employed for interactive visualizations.

## Running the Application

To launch the web application, do the following from the command line or Terminal:

Open a command prompt or terminal.

Go into the folder where you have stored `streamlit_app.py`.

Type in the command `streamlit run streamlit_app.py`.

The application will open in your web browser at the local address given by Streamlit.
Project Structure

The project structure is as described below:
- `app/` - Contains `streamlit_app.py`, the main entry point of the application.

- `tab_df/` - Contains `display.py` and `logics.py` for DataFrame functionalities.
- `tab_num/` - Contains numeric data processing and display scripts.
- `tab_text/` - Contains modules for text data analysis and visualizations.
- `tab_date/` - Contains analysis for datetime data.
- `requirements.txt` - Lists all packages required for the application to run.
## Acknowledgments

The code in this project uses the following open-source code that is copyrighted by the following people/firms:

* Streamlit Team, Streamlit framework, https://streamlit.io,
* Pandas Development Team, Pandas library, https://pandas.pydata.org,
* Authors of Altair Visualization, Altair library, https://altair-viz.github.io
We also reused ideas and code on Stack Overflow under proper licensing.

