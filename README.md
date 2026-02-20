# 🏅 Olympics Data Analysis Web App

An interactive Streamlit web application that analyzes 120 years of Olympics data.  
This project provides Medal Tally, Overall Olympics Trends, and Country-wise Performance Analysis using Python, Pandas, Seaborn, Matplotlib.

---

## 🚀 Features

### 1️⃣ Medal Tally
- Medal count by country
- Filter by Year / Overall
- Filter by Country / Overall
- Auto calculation: Gold, Silver, Bronze, Total

### 2️⃣ Overall Olympics Analysis
- Total Editions
- Host Cities
- Sports count
- Events count
- Athletes count
- Participating Nations
- Trend charts:
  - Nations over time
  - Events over time
  - Sports over time
  - Athletes over time

### 3️⃣ Country-wise Analysis
- Year-wise medal timeline
- Participation trend
- Sport-wise success
- Heatmaps
- Top 10 most successful athletes of selected country

---

## 📁 Project Structure

project/
│
├── data/
│   ├── athlete_events.csv
│   └── noc_regions.csv
│
├── notebook/
│   └── olympics-analysis.ipynb
│
├── scripts/
│   ├── app.py
│   ├── helper.py
│   └── preprocessor.py
│
├── images/
│   ├── medal_tally.png
│   ├── overall_analysis.png
│   └── country_wise.png
│
└── README.md

👉 This structure is clean and shows perfectly on GitHub (no mashup).

---

## 📊 Dataset Source

Kaggle Dataset:  
https://www.kaggle.com/heesoo37/120-years-of-olympic-history-athletes-and-results

---

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook

---

## 🧩 File Description

### preprocessor.py
- Filters Summer Olympics
- Merges region data
- Handles duplicates
- One-hot encoding for Medal column
- Preprocess clean dataset

### helper.py
Main analytics functions:
- fetch_medal_tally()
- yearwise_medal_tally()
- most_successful()
- most_successful_countrywise()
- country_event_heatmap()

### app.py
Streamlit interface:
- Sidebar filters
- Medal Tally page
- Overall Analysis page
- Country-wise Analysis page

---

## 🔧 How to Run

### 1️⃣ Clone Repository
git clone <your_repo_link>
cd project

### 2️⃣ Install Dependencies
pip install -r requirements.txt

If missing requirements.txt:
pip install streamlit pandas numpy seaborn matplotlib plotly

### 3️⃣ Run Application
streamlit run scripts/app.py

App opens at:
http://localhost:8501/

---

## 📷 Screenshots

(When repo is online, add images like:)

![Medal Tally](images/medal_tally.png)  
![Overall Analysis](images/overall_analysis.png)  
![Country-wise Analysis](images/country_wise.png)

---

## 👨‍💻 Author

Anoop Singh  
Email: anoorprjy@gmail.com

---