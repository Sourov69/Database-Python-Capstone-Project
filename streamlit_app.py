import os
from dotenv import load_dotenv
from db import MysqlDatabase
import pandas as pd
import streamlit as st
load_dotenv()

# Apk Title
st.title("This is My Database Project")

## Input box form setup for database connection
with st.form("Connect with the Database"):
    host = st.text_input("host_name")
    user = st.text_input("user_name")
    password = st.text_input("password")
    database = st.selectbox(
        "Select Database",
        ["doctor_scraper", "zomato", "swiggy"])
    submit = st.form_submit_button("Connect to the Database")

if submit:
    ## Create Database Object
    st.session_state.db = MysqlDatabase(
        host = host,
        user = user,
        password = password,
        database = database
    )
    st.session_state.database = database

if "db" in st.session_state:
    db = st.session_state.db
    if st.button("Show Databases"):
        st.write(pd.DataFrame(db.show_databases()))
    if st.button("Show Tables"):
        st.write(pd.DataFrame(db.show_all_tables(st.session_state.database)))


