import google.generativeai as genai
import sys
from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("listing all available models...")
try:
    for m in genai.list_models():
        print(f"Name:{m.supported_generation_methods}")
except Exception as e:
    print(f"Error: {e}",file=sys.stderr)
    sys.exit(1)


