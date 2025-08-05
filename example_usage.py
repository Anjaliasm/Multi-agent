from job_screening_system import JobScreeningSystem
import os
import json

def main():
    # Initialize the job screening system
    system = JobScreeningSystem()
    
    # Sample job description
    job_title = "Python Developer"
    job_description = """
    We are looking for a Python Developer to join our engineering team and help us develop high-quality software solutions.

    Required Skills:
    - Proficient in Python programming
    - Experience with web frameworks (Django, Flask)
    - Knowledge of front-end technologies (HTML, CSS, JavaScript)
    - Understanding of RESTful APIs
    - Familiarity with databases (SQL, NoSQL)

    Experience: At least 3 years of software development experience

    Education: Bachelor's degree in Computer Science or related field

    Responsibilities:
    - Design and develop high-quality software
    - Write clean, efficient, and well-documented code
    - Troubleshoot and debug applications
    - Collaborate with cross-functional teams

    Preferred Qualifications:
    - Experience with cloud services (AWS, Azure)
    - Knowledge of Docker and Kubernetes
    - Experience with data science libraries
    """
    
    # Sample CVs
    cv_list = [
        {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "text": """
            JOHN DOE
            Software Developer
            john.doe@example.com | (123) 456-7890

            SKILLS
            - Python, Django, Flask
            - JavaScript, React
            - SQL, MongoDB
            - RESTful API design
            - Git version control
            - AWS (S3, EC2, Lambda)

            WORK EXPERIENCE
            Senior Developer, Tech Solutions Inc. (2020-Present)
            - Developed and maintained multiple Python applications
            - Designed RESTful APIs consumed by front-end applications
            - Implemented CI/CD pipelines to improve deployment efficiency

            Python Developer, CodeCorp (2018-2020)
            - Built web applications using Django framework
            - Integrated third-party APIs into existing applications
            - Optimized database queries to improve performance

            EDUCATION
            Bachelor of Science in Computer Science
            University of Technology (2014-2018)

            CERTIFICATIONS
            - AWS Certified Developer
            - MongoDB Certified Developer

            PROJECTS
            - Customer Management System: Developed a Django application for tracking customer interactions
            - Data Analysis Tool: Created a Python tool for analyzing sales data
            """
        },
        {
            "name": "Jane Smith",
            "email": "jane.smith@example.com",
            "text": """
            JANE SMITH
            Full Stack Developer
            jane.smith@example.com | (987) 654-3210

            SKILLS
            - JavaScript, TypeScript, React, Vue.js
            - Node.js, Express
            - HTML5, CSS3, SASS
            - GraphQL
            - MySQL, PostgreSQL
            - Docker

            WORK EXPERIENCE
            Full Stack Developer, WebTech Solutions (2019-Present)
            - Developed front-end interfaces using React and Vue.js
            - Built back-end services with Node.js and Express
            - Implemented responsive design principles for mobile compatibility

            Front-End Developer, UI Experts (2017-2019)
            - Created interactive web applications using JavaScript frameworks
            - Collaborated with UX designers to implement user interface designs
            - Optimized web applications for maximum speed and scalability

            EDUCATION
            Master of Science in Information Technology
            State University (2015-2017)

            Bachelor of Arts in Graphic Design
            Design Institute (2011-2015)

            CERTIFICATIONS
            - Google Professional Web Developer
            - UI/UX Design Certification

            PROJECTS
            - E-commerce Platform: Developed a full-stack online store with payment processing
            - Portfolio Generator: Created a tool for designers to showcase their work
            """
        },
        {
            "name": "Michael Johnson",
            "email": "michael.johnson@example.com",
            "text": """
            MICHAEL JOHNSON
            Backend Developer
            michael.johnson@example.com | (555) 123-4567

            SKILLS
            - Python, Flask, FastAPI
            - Java, Spring Boot
            - Database design (PostgreSQL, MongoDB)
            - Microservice architecture
            - Docker, Kubernetes
            - Linux system administration

            WORK EXPERIENCE
            Backend Engineer, DataTech Inc. (2021-Present)
            - Designed and implemented RESTful APIs using Python and FastAPI
            - Developed microservices for a distributed system architecture
            - Optimized database queries resulting in 30% performance improvement

            Software Developer, EnterpriseApps (2017-2021)
            - Maintained and enhanced Java-based enterprise applications
            - Implemented new features based on business requirements
            - Participated in code reviews and mentored junior developers

            EDUCATION
            Master of Science in Computer Engineering
            Tech University (2015-2017)

            Bachelor of Science in Software Engineering
            State Technical College (2011-2015)

            CERTIFICATIONS
            - Certified Kubernetes Administrator
            - Oracle Certified Java Developer

            PROJECTS
            - API Gateway: Developed a custom API gateway using Python and FastAPI
            - Database Migration Tool: Created a tool to migrate data between different database systems
            """
        }
    ]
    
    print("\n===== JOB SCREENING SYSTEM DEMONSTRATION =====\n")
    
    # Step 1: Process job description
    print("Step 1: Processing job description...")
    job_id, jd_data = system.process_job_description(job_description, job_title)
    print(f"Job ID: {job_id}")
    print("Job Description Parsed Data:")
    print(json.dumps(jd_data, indent=2))
    print("\n" + "-"*50 + "\n")
    
    # Step 2: Process candidate CVs
    print("Step 2: Processing candidate CVs...")
    candidate_ids = []
    
    for idx, cv_info in enumerate(cv_list):
        print(f"\nProcessing CV {idx+1}: {cv_info['name']}")
        candidate_id, cv_data = system.process_cv(
            cv_info['text'], 
            cv_info['name'], 
            cv_info['email']
        )
        candidate_ids.append(candidate_id)
        print(f"Candidate ID: {candidate_id}")
        print("CV Parsed Data:")
        print(json.dumps(cv_data, indent=2))
    
    print("\n" + "-"*50 + "\n")
    
    # Step 3: Match candidates to job
    print("Step 3: Matching candidates to job...")
    match_results = []
    
    for idx, candidate_id in enumerate(candidate_ids):
        print(f"\nMatching candidate: {cv_list[idx]['name']}")
        match_id, match_score, match_details = system.match_candidate_to_job(job_id, candidate_id)
        match_results.append({
            "match_id": match_id,
            "candidate_name": cv_list[idx]['name'],
            "match_score": match_score,
            "match_details": match_details
        })
        print(f"Match Score: {match_score}%")
        print("Match Details:")
        print(json.dumps(match_details, indent=2))
    
    print("\n" + "-"*50 + "\n")
    
    # Step 4: Shortlist candidates
    print("Step 4: Shortlisting candidates...")
    shortlisted_ids = system.shortlist_candidates(job_id)
    
    shortlisted_names = []
    for result in match_results:
        if result["match_id"] in shortlisted_ids:
            shortlisted_names.append(result["candidate_name"])
    
    print(f"Shortlisted {len(shortlisted_ids)} candidates:")
    for name in shortlisted_names:
        print(f"- {name}")
    
    print("\n" + "-"*50 + "\n")
    
    # Step 5: Send interview requests
    print("Step 5: Sending interview requests...")
    system.send_interview_requests(job_id)
    
    print("\n===== DEMONSTRATION COMPLETE =====\n")
    
    # Summary of results
    print("SUMMARY OF RESULTS:")
    print(f"Job: {job_title}")
    print(f"Total candidates: {len(cv_list)}")
    print(f"Shortlisted candidates: {len(shortlisted_ids)}")
    print("\nCandidate match scores:")
    
    sorted_results = sorted(match_results, key=lambda x: x["match_score"], reverse=True)
    
    for result in sorted_results:
        shortlisted = "✓" if result["match_id"] in shortlisted_ids else " "
        print(f"[{shortlisted}] {result['candidate_name']}: {result['match_score']}%")

if __name__ == "__main__":
    main()
