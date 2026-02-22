import os
from dotenv import load_dotenv
import google.genai as genai

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
model = os.getenv("MODEL")

client = genai.Client(api_key=API_KEY)