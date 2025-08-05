# agents/communication_agent.py

import requests
import json
import time

class CommunicationAgent:
    def __init__(self, model="llama2", api_url="http://localhost:11434/api/generate", max_retries=3):
        """
        Initialize the Communication Agent with Ollama

        Args:
            model (str): The model name to use with Ollama
            api_url (str): The URL for Ollama's API
            max_retries (int): Number of retries for API call
        """
        self.model = model
        self.api_url = api_url
        self.max_retries = max_retries

    def call_ollama(self, prompt):
        """
        Make a call to the Ollama API with retry mechanism

        Args:
            prompt (str): The prompt to send to Ollama

        Returns:
            str: The raw text response from the model
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        for attempt in range(self.max_retries):
            try:
                response = requests.post(self.api_url, json=payload)
                print(f"📡 Status Code: {response.status_code}")

                if response.status_code == 200:
                    data = response.json()
                    if 'response' in data:
                        return data['response']
                    else:
                        raise Exception("❌ 'response' key not found in Ollama response!")
                else:
                    print(f"⚠️ Attempt {attempt+1} failed. Retrying...")
                    time.sleep(1)

            except Exception as e:
                print(f"🧨 Error on attempt {attempt+1}: {str(e)}")
                time.sleep(1)

        raise Exception("🔥 Failed to get valid response from Ollama after multiple retries.")

    def generate_interview_request(self, candidate_name, job_title, match_score):
        """
        Generate a professional interview request email

        Args:
            candidate_name (str): Name of the candidate
            job_title (str): Title of the job
            match_score (float): Match score percentage

        Returns:
            tuple: (email_subject, email_body)
        """
        prompt = f"""
        Write a professional email inviting a candidate for a job interview.

        Details:
        - Candidate Name: {candidate_name}
        - Job Title: {job_title}
        - Match Score: {match_score}%

        The email should:
        1. Be professional but friendly
        2. Congratulate the candidate on being shortlisted
        3. Invite them to schedule an interview
        4. Keep it concise (3-4 paragraphs max)
        5. Include a clear subject line starting with "Interview Invitation:"

        Format your response as:
        Subject: Interview Invitation: [Job Title]

        [Your email body here]
        """

        try:
            response_text = self.call_ollama(prompt)

            # Extract subject and body
            lines = response_text.strip().split('\n')
            subject = f"Interview Invitation: {job_title}"
            body = ""

            for i, line in enumerate(lines):
                if line.lower().startswith("subject:"):
                    subject = line[len("subject:"):].strip()
                    body_start = i + 1
                    while body_start < len(lines) and not lines[body_start].strip():
                        body_start += 1
                    body = "\n".join(lines[body_start:]).strip()
                    break
            else:
                body = response_text.strip()

            return subject, body

        except Exception as e:
            print(f"❌ Error generating interview request: {str(e)}")

            # Fallback message
            subject = f"Interview Invitation: {job_title} Position"
            body = f"""
            Dear {candidate_name},

            Congratulations! You have been shortlisted for the {job_title} position based on your qualifications and a match score of {match_score}%.
            
            We would like to schedule an interview with you to further explore this opportunity.

            Please reply to this email with your availability over the coming days.

            Looking forward to connecting with you!

            Best regards,  
            The Hiring Team
            """
            return subject, body
