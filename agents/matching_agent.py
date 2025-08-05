# agents/matching_agent.py
import requests
import json

class MatchingAgent:
    def __init__(self, model="llama2", api_url="http://localhost:11434/api/generate"):
        """
        Initialize the Matching Agent with Ollama
        
        Args:
            model (str): The model name to use with Ollama
            api_url (str): The URL for Ollama's API
        """
        self.model = model
        self.api_url = api_url
    
    def call_ollama(self, prompt):
        """
        Make a call to the Ollama API
        
        Args:
            prompt (str): The prompt to send to Ollama
            
        Returns:
            dict: The parsed response from Ollama
        """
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
    
    def calculate_match(self, job_data, candidate_data):
        """
        Calculate how well a candidate matches a job
        
        Args:
            job_data (dict): Structured job description data
            candidate_data (dict): Structured candidate CV data
            
        Returns:
            tuple: (match_score, match_details) 
                  match_score is a percentage (0-100)
                  match_details is a dict with category scores and explanations
        """
        # Create a prompt for the LLM to analyze the match
        prompt = f"""
        Calculate how well this candidate matches the job requirements.
        
        Job Requirements:
        - Required Skills: {', '.join(job_data.get('required_skills', []))}
        - Experience: {job_data.get('experience_years', 'Not specified')}
        - Education: {job_data.get('education', 'Not specified')}
        - Responsibilities: {', '.join(job_data.get('responsibilities', []))}
        - Preferred Qualifications: {', '.join(job_data.get('preferred_qualifications', []))}
        
        Candidate Profile:
        - Skills: {', '.join(candidate_data.get('skills', []))}
        - Work Experience: {json.dumps(candidate_data.get('work_experience', []))}
        - Education: {', '.join(candidate_data.get('education', []))}
        - Certifications: {', '.join(candidate_data.get('certifications', []))}
        - Projects: {', '.join(candidate_data.get('projects', []))}
        
        Rate the match in the following categories:
        1. Skills Match (0-100%)
        2. Experience Match (0-100%)
        3. Education Match (0-100%)
        4. Overall Match (0-100%)
        
        For each category, provide a brief explanation of your rating. Finally, provide an overall match percentage.
        
        Format your response as JSON with the following structure:
        {{
          "skills_match": {{ "score": 85, "explanation": "The candidate has most of the required skills..." }},
          "experience_match": {{ "score": 70, "explanation": "The candidate has X years of experience..." }},
          "education_match": {{ "score": 90, "explanation": "The candidate has the required degree..." }},
          "overall_match": {{ "score": 80, "explanation": "Overall, this candidate is a good fit because..." }}
        }}
        """
        
        # Call Ollama API
        response = self.call_ollama(prompt)
        
        try:
            # Extract the JSON part from the response
            response_text = response.get('response', '')
            
            # Find JSON in the response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                match_details = json.loads(json_str)
                
                # Extract the overall match score
                overall_match = match_details.get('overall_match', {}).get('score', 0)
                
                return overall_match, match_details
            else:
                # Fallback if we can't extract valid JSON
                # Use a simple algorithm to calculate match if LLM doesn't return proper JSON
                
                # Simple skill matching
                required_skills = set([s.lower() for s in job_data.get('required_skills', [])])
                candidate_skills = set([s.lower() for s in candidate_data.get('skills', [])])
                
                if required_skills:
                    skills_intersection = required_skills.intersection(candidate_skills)
                    skills_score = len(skills_intersection) / len(required_skills) * 100
                else:
                    skills_score = 50  # Default value if no required skills specified
                
                # Simple default scores if we can't extract from LLM
                experience_score = 50
                education_score = 50
                
                # Calculate overall score
                overall_score = (skills_score + experience_score + education_score) / 3
                
                match_details = {
                    "skills_match": {
                        "score": skills_score,
                        "explanation": f"Matched {len(skills_intersection)} out of {len(required_skills)} required skills"
                    },
                    "experience_match": {
                        "score": experience_score,
                        "explanation": "Could not determine experience match from available data"
                    },
                    "education_match": {
                        "score": education_score,
                        "explanation": "Could not determine education match from available data"
                    },
                    "overall_match": {
                        "score": overall_score,
                        "explanation": "Basic match calculation based primarily on skills overlap"
                    }
                }
                
                return overall_score, match_details
                
        except Exception as e:
            print(f"Error parsing Ollama response: {str(e)}")
            # Return a default score and empty details if parsing fails
            return 0, {"error": str(e)}
