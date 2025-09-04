from config import GEMINI_API_KEY
import google.generativeai as genai

class NaveenChatBot:
    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-1.5-flash")


    def ask(self, prompt: str, history: list = None) -> str:
        try:
            context = ""
            if history:
                for role, message in history:
                    context += f"{role}: {message}\n"

            full_prompt = f"{context}You: {prompt}\nBot:"

            response = self.model.generate_content(full_prompt)
            return response.text 
        except Exception as e:
            return f"⚠️ Error: {str(e)}" 