from dotenv import load_dotenv
import os

def load_env():
    load_dotenv()
    return {
        "sandbox_api_key": os.getenv("SANDBOX_API_KEY"),
        "gemini_api_key": os.getenv("GEMINI_API_KEY"),
    }
