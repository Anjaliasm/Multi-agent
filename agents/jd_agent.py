import requests
import json

class JDParserAgent:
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

    def parse(self, jd_text):
        """
        Parses a job description into structured fields.

        Args:
            jd_text (str): The raw job description text

        Returns:
            dict: Parsed job fields like title, skills, education, experience, etc.
        """
        prompt = f"""
        Extract structured information from the following job description:

        Job Description:
        {jd_text}

        Return the result in the following JSON format:
        {{
            "title": "Job Title",
            "required_skills": ["Skill 1", "Skill 2"],
            "experience_years": "Minimum X years",
            "education": "Required education level",
            "responsibilities": ["Responsibility 1", "Responsibility 2"],
            "preferred_qualifications": ["Qualification 1", "Qualification 2"]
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
            print(f"Error parsing JD: {e}")
            return {}
