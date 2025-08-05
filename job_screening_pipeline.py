from agents.jd_agent import JDParserAgent
from agents.cv_agent import CVParserAgent
from agents.matching_agent import MatchingAgent
from agents.shortlist_agent import ShortlistingAgent
from agents.communication_agent import CommunicationAgent
from agents.database_agent import DatabaseAgent

print("🚀 Starting the job screening pipeline...")

# Sample job description and candidate CV text (replace with actual input or file reading logic)
job_description = """
We are looking for a Software Engineer with experience in Python, Django, and REST APIs.
The ideal candidate should have at least 2 years of experience, a degree in Computer Science,
and strong problem-solving skills.
"""

candidate_cv = """
John Doe is a software developer with 3 years of experience working on web applications.
He is proficient in Python, Django, Flask, and RESTful services.
He holds a B.Tech in Computer Science and has worked on several backend projects.
"""

# Step 1: Initialize agents
print("⚙️ Initializing agents...")
jd_agent = JDParserAgent()
cv_agent = CVParserAgent()
matching_agent = MatchingAgent()
shortlisting_agent = ShortlistingAgent()
communication_agent = CommunicationAgent()
db_agent = DatabaseAgent("job_screening.db")

# Step 2: Parse job description
print("\n📄 Parsing job description...")
job_data = jd_agent.parse(job_description)
print("📝 Parsed Job Data:", job_data)

# Step 3: Parse candidate CV
print("\n📄 Parsing candidate CV...")
candidate_data = cv_agent.parse(candidate_cv)
print("👤 Parsed Candidate Data:", candidate_data)

# Step 4: Calculate match score
print("\n🧮 Calculating match score...")
match_score, match_details = matching_agent.calculate_match(job_data, candidate_data)
print(f"🎯 Match Score: {match_score}%")
print("📊 Match Details:", match_details)

# Step 5: Decide if candidate is shortlisted
print("\n📋 Checking if candidate is shortlisted...")
is_shortlisted = shortlisting_agent.is_shortlisted(match_score)
print("✅ Shortlisted:", is_shortlisted)

# Step 6: Store job, candidate, and match result in database
print("\n💾 Storing job and candidate data into database...")
job_id = db_agent.store_job(job_data)
candidate_id = db_agent.store_candidate(candidate_data)
match_id = db_agent.store_match_result(job_id, candidate_id, match_score, match_details)
print(f"🗂️ Stored IDs - Job: {job_id}, Candidate: {candidate_id}, Match: {match_id}")

# Step 7: Send interview invitation if shortlisted
if is_shortlisted:
    print("\n📧 Generating interview invitation...")
    subject, email_body = communication_agent.generate_interview_request(
        candidate_name="John Doe",
        job_title="Software Engineer",
        match_score=match_score
    )
    print(f"\n📨 Email Subject:\n{subject}")
    print(f"\n📨 Email Body:\n{email_body}")
else:
    print("\n❌ Candidate not shortlisted. No email sent.")

print("\n✅ Job screening pipeline completed successfully!")
