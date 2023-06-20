import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class TrendAnalyzer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def analyze_trends(self, posts):
        if not self.client.api_key:
            return [
                {"Trend": "Chelsea Boots", "Frequency_Score": 8, "Example_Quote": "Does anyone know where to buy good Chelsea Boots?"}
            ]

        sample_text = "\n".join(posts[:100])[:10000]

        prompt = f"""
        You are an expert market analyst identifying emerging trends from social media data.
        Read the following posts from a subreddit and identify the top 3 emerging product or topic trends.
        Provide a frequency score (1-10) indicating how prevalent the trend is, and pull an example quote.
        
        Posts:
        {sample_text}
        
        Return exactly a JSON object with a key 'trends' containing a list of objects:
        {{
            "trends": [
                {{
                    "Trend": "...",
                    "Frequency_Score": 8,
                    "Example_Quote": "..."
                }}
            ]
        }}
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            data = json.loads(content)
            return data.get("trends", [])
        except Exception as e:
            print(f"LLM Error: {e}")
            return []
