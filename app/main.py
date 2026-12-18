#streamlit run app/man.py
import streamlit as st
import os
import sys


# os.path.dirname(__file__) # app
# os.path.join(os.path.dirname(__file__), "..") # parent dir -> DocManager
# base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# sys.path.append(base_dir)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)


from db.database import init_db

st.set_page_config(page_title="DocManager",page_icon = "📚", layout="wide")

st.title("🗂️ Smart PDF Document Manager")

st.divider()

init_db()

tabs = st.tabs(["Upload", "Search & View", "Analytics"])

with tabs[0]:
    pass


with tabs[1]:
    pass


with tabs[2]:
    pass