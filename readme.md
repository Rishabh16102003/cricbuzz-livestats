# 🏏 Cricbuzz LiveStats
### Real-Time Cricket Insights & SQL-Based Analytics

An interactive cricket analytics dashboard built using **Python, Streamlit, PostgreSQL, and Cricbuzz API**.

This project provides real-time cricket match updates, player statistics, and advanced SQL analytics through an easy-to-use web interface.

---

## Dashboard Preview

### Home Page
![Home](screenshots/home.png)

### Live Score
![Live Score](screenshots/live-score-page.png)

### Detailed Scorecard
![Scorecard](screenshots/detailed-scorecard.png)

### Player Profile
![Player-Profile](screenshots/player-profile.png.png)

### SQL Analysis
![Sql Queries](screenshots/sql-queries.png)

### CRUD
![CRUD operations](screenshots/crud-page.png)

---
# 📌 Project Features

## 1️⃣ Live Match Page
- Fetches real-time match data from Cricbuzz API
- Displays:
  - Live score
  - Batting statistics
  - Bowling statistics
  - Match status
  - Venue details

---

## 2️⃣ Top Player Stats Page
Shows top cricket player performances including:

- Most Runs
- Highest Score
- Most Wickets
- Best Bowling Figures

---

## 3️⃣ SQL Analytics Page

This page includes **25 analytical SQL queries** categorized into:

### Beginner
Basic SQL queries using:
- SELECT
- WHERE
- GROUP BY
- ORDER BY

### Intermediate
Uses:
- JOIN
- Subqueries
- Aggregations

### Advanced
Uses:
- Window Functions
- CTEs
- Complex Analytics

---

## 4️⃣ CRUD Operations Page

Allows full database management:

- ➕ Create records
- 📖 Read records
- ✏ Update records
- ❌ Delete records

---

# 🛠 Tech Stack

| Technology | Usage |
|------------|------|
| Python | Backend Programming |
| Streamlit | Web Dashboard |
| PostgreSQL | Database |
| Pandas | Data Processing |
| REST API | Cricbuzz Data |
| JSON | API Handling |

---

# 📂 Project Structure

Cricbuzz-LiveStats
│
├── main.py
├── pages
│ ├── Live_Match.py
│ ├── Top_Player_Stats.py
│ ├── SQL_Analytics.py
│ ├── CRUD_Operations.py
│
├── utils
│ ├── db_connection.py
│ ├── api_handler.py
│
├── requirements.txt
└── README.md


---

# ⚙ Installation

### 1️⃣ Clone the repository

git clone https://github.com/Rishabh16102003/cricbuzz-livestats.git

---

### 2️⃣ Install dependencies

pip install -r requirements.txt
---

### 3️⃣ Configure API Key
Create `.env`
API_KEY = your_cricbuzz_api_key


---

### 4️⃣ Run Streamlit App
streamlit run main.py


---

# 📊 SQL Analytics

The project contains **25 SQL practice queries**:

| Level | Queries |
|------|------|
| Beginner | 1–8 |
| Intermediate | 9–16 |
| Advanced | 17–25 |

These queries analyze:

- Player performance
- Toss impact
- Batting partnerships
- Venue analysis
- Player rankings
- Match predictions

---

# 🎯 Business Use Cases

- Sports Media & Broadcasting
- Fantasy Cricket Platforms
- Cricket Analytics Firms
- Educational SQL Learning
- Sports Betting Analysis

---

# 👨‍💻 Author

**Rishabh Singh**

Python Developer | Data Analytics | SQL

---

# ⭐ Future Improvements

- Data Visualization Charts
- Match Prediction Model
- Player Comparison Dashboard
- Historical Match Analysis




