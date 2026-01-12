import os
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()

class GeminiModel:
    def __init__(self, model_name="gemini-2.5-flash"):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        for attempt in range(5):
            try:
                # REVERT TO ULTRA-SAFE MODE
                # 15 seconds guarantees we stay under the limit (4 requests/min)
                time.sleep(15) 
                
                response = self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt
                )
                return response.text.strip()

            except Exception as e:
                # We shouldn't hit this often with 15s delay, but keep the safety net
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    wait = 40 # Standard wait
                    print(f"\n⚠️ Rate limit hit. Cooling down for {wait}s... (Attempt {attempt+1}/5)")
                    time.sleep(wait)
                else:
                    print(f"\n❌ Error with {self.model_name}: {e}")
                    return "ERROR"

        return "ERROR"

def load_models():
    return {
        "gemini": GeminiModel()
    }