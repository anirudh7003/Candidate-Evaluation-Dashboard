# 📊 Candidate Evaluation Dashboard

## 🚀 Project Overview

The **Candidate Evaluation Dashboard** is a web-based application designed to help HR professionals efficiently manage and evaluate candidates based on their skills and experience.

This system allows users to:

* Store and manage candidate profiles
* Assign skill evaluation scores
* Automatically calculate candidate performance scores
* Rank candidates based on their overall performance
* Visualize insights through an interactive dashboard

Built using **Python, Streamlit, and SQLite**, this project is lightweight, fast, and easy to deploy.

---

## 🧠 Scoring Logic

**Final Score = (Average Skill Score × 0.7) + (Experience × 0.3)**

This ensures a balanced evaluation between technical skills and real-world experience.

---

## 🏗️ Project Structure

```
candidate_dashboard/
│
├── app.py
├── database.py
├── scoring.py
├── candidates.db
├── requirements.txt
├── README.md
└── assets/
    ├── dashboard.png
    ├── skill_evaluation.png
    ├── add_candidate.png
    └── profile.png
```

---

## ⚙️ Features

### ➕ Add Candidate

* Capture candidate details including ID, name, email, experience, and skills

---

### 🧮 Skill Evaluation

* Assign scores (1–10) for multiple skills
* Supports dynamic skill entry

---

### 📊 Dashboard

* Displays:

  * Total candidates
  * Average experience
  * Candidate rankings
  * Skill insights

---

### 👤 Candidate Profile

* View full candidate details
* Inspect skill scores
* Analyze individual performance

---

## 🖥️ Application Screenshots

### 📊 Dashboard

![Dashboard](assets/dashboard.png)

---

### 🧮 Skill Evaluation

![Skill Evaluation](assets/skill_evaluation.png)

---

### ➕ Add Candidate

![Add Candidate](assets/add_candidate.png)

---

### 👤 Candidate Profile

![Candidate Profile](assets/profile.png)

---

## 🛠️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-username/candidate-dashboard.git
cd candidate-dashboard
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run Application

```bash
streamlit run app.py
```

---

## 📦 Requirements

```
streamlit
pandas
matplotlib
```

---

## 📈 Future Enhancements

* Resume parsing using NLP
* AI-based candidate scoring
* Advanced filtering (role-based)
* Export reports (PDF/Excel)
* Cloud deployment

---

## 💡 Use Case

* HR candidate screening
* Hiring analytics
* Academic projects
* Portfolio demonstration

---

## 🧑‍💻 Author

**Anirudh / Yoosaf**
AI & Data Science Engineer

---

## ⭐ Final Note

This project demonstrates:

* Full-stack development
* Data-driven decision systems
* Real-world HR application design

👉 Feel free to fork, improve, and contribute!
