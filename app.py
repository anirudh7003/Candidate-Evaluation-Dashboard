import streamlit as st
import pandas as pd
from database import connect, create_tables
from scoring import calculate_final_score

create_tables()

st.title("📊 Candidate Evaluation Dashboard")

menu = ["Add Candidate", "Skill Evaluation", "Dashboard", "Profile"]
choice = st.sidebar.selectbox("Menu", menu)

conn = connect()
cursor = conn.cursor()

# ---------------- ADD CANDIDATE ----------------
if choice == "Add Candidate":
    st.header("Add Candidate")

    cid = st.text_input("Candidate ID")
    name = st.text_input("Name")
    email = st.text_input("Email")
    exp = st.number_input("Experience (years)", 0, 50)
    primary = st.text_input("Primary Skill")
    secondary = st.text_input("Secondary Skill")
    edu = st.text_input("Education")

    if st.button("Add"):
        cursor.execute("INSERT INTO candidates VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (cid, name, email, exp, primary, secondary, edu))
        conn.commit()
        st.success("Candidate Added")

# ---------------- SKILL EVALUATION ----------------
elif choice == "Skill Evaluation":
    st.header("Skill Evaluation")

    candidates = pd.read_sql("SELECT * FROM candidates", conn)
    cid = st.selectbox("Select Candidate", candidates["candidate_id"])

    skill = st.text_input("Skill Name")
    score = st.slider("Score", 1, 10)

    if st.button("Add Score"):
        cursor.execute("INSERT INTO skill_scores (candidate_id, skill_name, score) VALUES (?, ?, ?)",
                       (cid, skill, score))
        conn.commit()
        st.success("Score Added")

# ---------------- DASHBOARD ----------------
elif choice == "Dashboard":
    st.header("Dashboard")

    candidates = pd.read_sql("SELECT * FROM candidates", conn)
    scores = pd.read_sql("SELECT * FROM skill_scores", conn)

    final_scores = []

    for _, row in candidates.iterrows():
        cid = row["candidate_id"]
        exp = row["experience"]

        skill_data = scores[scores["candidate_id"] == cid]["score"].tolist()
        final = calculate_final_score(skill_data, exp)

        final_scores.append((row["name"], exp, final))

    df = pd.DataFrame(final_scores, columns=["Name", "Experience", "Score"])
    df = df.sort_values(by="Score", ascending=False)

    st.subheader("🏆 Rankings")
    st.dataframe(df)

    st.metric("Total Candidates", len(df))
    st.metric("Avg Experience", round(df["Experience"].mean(), 2))

# ---------------- PROFILE ----------------
elif choice == "Profile":
    st.header("Candidate Profile")

    candidates = pd.read_sql("SELECT * FROM candidates", conn)
    cid = st.selectbox("Select Candidate", candidates["candidate_id"])

    profile = candidates[candidates["candidate_id"] == cid]
    st.write(profile)

    scores = pd.read_sql(f"SELECT * FROM skill_scores WHERE candidate_id='{cid}'", conn)
    st.write("Skill Scores", scores)