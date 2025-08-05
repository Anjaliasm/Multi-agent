from agents.database_agent import DatabaseAgent

# ✅ Initialize the database agent
db_agent = DatabaseAgent()

# 🧾 Your custom job data
custom_job = {
    "title": "Machine Learning Engineer",
    "required_skills": ["Python", "TensorFlow", "Data Analysis"],
    "experience_years": 2,
    "education": "B.Tech in Computer Science",
    "responsibilities": ["Build ML pipelines", "Deploy models", "Data preprocessing"],
    "preferred_qualifications": ["AWS", "Docker"]
}

# 👩‍💻 Your custom candidate data
custom_candidate = {
    "name": "Anjali Mishra",
    "skills": ["Python", "Data Analysis", "TensorFlow", "Pandas"],
    "work_experience": [
        {"company": "TechCo", "role": "Data Scientist", "years": 2}
    ],
    "education": ["B.Tech in Computer Science"],
    "certifications": ["AWS Certified ML Practitioner"],
    "projects": ["Sales Forecasting", "Resume Parser"]
}

# 🧠 Store them into SQLite
job_id = db_agent.store_job(custom_job)
candidate_id = db_agent.store_candidate(custom_candidate)

# 📊 Optional: Store match result manually
match_score = 85.0
match_details = {
    "skills_match": {"score": 90, "explanation": "High overlap in required skills"},
    "experience_match": {"score": 80, "explanation": "Matches required years"},
    "education_match": {"score": 100, "explanation": "Exact match"},
    "overall_match": {"score": 85, "explanation": "Strong overall fit"}
}
db_agent.store_match_result(job_id, candidate_id, match_score, match_details)

print(f"✅ Data inserted: Job ID = {job_id}, Candidate ID = {candidate_id}")
