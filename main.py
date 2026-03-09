import streamlit as st
import pandas as pd
from sections import Live 
from sections import crud_operations
from sections import player_profile
from sections import sql
from sections import home

from db_connection import get_connection

conn=get_connection()
conn.autocommit=True
cur=conn.cursor()



# show_live_matches()
# profile()
# sql_queries()
# crud_page()

page = st.sidebar.selectbox(
    "Select Page",
    ['Home',"Live Matches", "Player Profile", "SQL Queries", "CRUD"]
)
if page=='Home':
     home.project_desc()
elif page == "Live Matches":
     Live.show_live_matches()
elif page == "Player Profile":
    player_profile.profile()
elif page == "SQL Queries":
    sql.sql_queries()
elif page == "CRUD":
      crud_operations.crud_page()

# tab1, tab2, tab3,tab4 = st.tabs(["Live Scores", "🏏 Player Profile",'🏏 SQL Queries And analytics 📊', "🎯CRUD"])
# with tab1:
#      show_live_matches()

# with tab2:
#       profile()

# with tab3:
#       sql_queries() 
           
# with tab4:
#       crud_page()   