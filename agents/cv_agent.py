import requests
import json

class CVParserAgent:
    def __init__(self, model="llama2", api_url="http://localhost:11434/api/generate"):
        self.model = model
        self.api_url = api_url

    def call_ollama(self, prompt):
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(self.api_url, json=payload)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Error calling Ollama API: {response.status_code}")

    def parse(self, cv_text):
        """
        Parses a raw CV/resume into structured fields.

        Args:
            cv_text (str): The raw resume text

        Returns:
            dict: Parsed CV fields like name, skills, education, experience, etc.
        """
        prompt = f"""
        Extract structured information from the following resume:

        Resume:
        {cv_text}

        Return the result in the following JSON format:
        {{
            "name": "Candidate Name",
            "email": "candidate@example.com",
            "phone": "optional",
            "skills": ["Python", "Machine Learning"],
            "education": ["B.E. in Computer Science - XYZ University"],
            "certifications": ["AWS Certified", "Google Data Engineer"],
            "work_experience": [
                {{
                    "company": "ABC Corp",
                    "position": "Software Engineer",
                    "duration": "2 years"
                }}
            ],
            "projects": ["AI Job Screening System", "Chatbot for College"]
        }}
        """

        response = self.call_ollama(prompt)

        try:
            response_text = response.get("response", "")
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start != -1 and json_end > json_start:
                parsed_json = response_text[json_start:json_end]
                return json.loads(parsed_json)
            else:
                raise ValueError("Could not extract valid JSON from model response.")
        except Exception as e:
            print(f"Error parsing CV: {e}")
            return {}
