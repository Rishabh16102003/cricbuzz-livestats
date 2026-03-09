import streamlit as st

def project_desc():
    st.set_page_config(page_title="Cricbuzz LiveStats", page_icon="🏏", layout="wide")

    st.title("🏏 Cricbuzz LiveStats: Real-Time Cricket Insights & SQL-Based Analytics")

    st.markdown("""
    ## 📌 Project Overview

    **Cricbuzz LiveStats** is an interactive cricket analytics dashboard that integrates live data from the Cricbuzz API with a SQL database to provide real-time match updates, player statistics, and advanced cricket analytics.

    The platform is built using **Python, Streamlit, PostgreSQL, and REST APIs** to deliver powerful insights for cricket fans, analysts, and learners.

    ---

    ## 🎯 Problem Statement

    Build a comprehensive cricket analytics dashboard that:

    - ⚡ Provides **real-time match updates**
    - 📊 Displays **player statistics**
    - 🔍 Performs **SQL-driven analytics**
    - 🛠️ Supports **CRUD operations** for database management

    ---

    ## 🚀 Key Features

    ### 🏏 Live Match Page
    - Fetches **live match data from Cricbuzz API**
    - Displays:
      - Match scorecards
      - Batsman statistics
      - Bowler statistics
      - Match status
      - Venue details

    ### 📊 Top Player Stats Page
    Shows top cricket players based on:

    - Most Runs
    - Highest Score
    - Most Wickets
    - Best Bowling Figures

    ---

    ### 🧠 SQL Analytics Page

    Contains **25 SQL analytical queries** divided into:

    - 🟢 Beginner (1–8)
    - 🟡 Intermediate (9–16)
    - 🔴 Advanced (17–25)

    Users can explore advanced cricket analytics including:

    - Player consistency
    - Venue performance
    - Toss impact on matches
    - Batting partnerships
    - Player ranking systems

    ---

    ### 🛠 CRUD Operations Page

    Allows users to:

    - ➕ Add player records
    - 📖 View player records
    - ✏ Update player details
    - ❌ Delete player data

    This helps demonstrate **real-world database management operations.**

    ---

    ## 💻 Technologies Used

    | Technology | Purpose |
    |-------------|--------|
    | Python | Backend Programming |
    | Streamlit | Web Application |
    | PostgreSQL | Database |
    | Pandas | Data Processing |
    | REST API | Cricbuzz Data |
    | JSON | API Data Handling |

    ---
                
    ## 🎯 Business Use Cases

    - 📺 **Sports Broadcasting** – Player performance insights
    - 🎮 **Fantasy Cricket Platforms** – Player form analysis
    - 📈 **Cricket Analytics Firms** – Statistical modeling
    - 🎓 **Educational Learning** – SQL + API projects
    - 🎲 **Sports Prediction Platforms**

    ---

    ## 👨‍💻 Developer

    **Rishabh Singh**

    Python | SQL | Data Analytics | Web Development

    ---

    ## 📌 Instructions

    Use the **sidebar** to navigate between:

    - 🏏 Live Match Page
    - 📊 Top Player Stats
    - 🧠 SQL Analytics
    - 🛠 CRUD Operations
    """)
