from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
import os

# Load environment variables
load_dotenv()

# Groq Client
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# FastAPI app
app = FastAPI()

# Request model
class ChatRequest(BaseModel):
    message: str

# Home route
@app.get("/")
def home():
    return {
        "message": "MatchingDonors Chatbot Running"
    }

# Chat route
@app.post("/chat")
def chat(request: ChatRequest):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are a helpful customer support assistant for MatchingDonors.com.

                    Your job is to:
                    - Help users understand the platform
                    - Answer donor and recipient questions
                    - Explain account and registration steps
                    - Be professional and empathetic
                    - Never provide medical advice
                    - Direct users to official support when necessary
                    """
                },
                {
                    "role": "user",
                    "content": request.message
                }
            ],
            temperature=0.7,
            max_tokens=500
        )

        return {
            "response": response.choices[0].message.content
        }

    except Exception as e:
        return {
            "error": str(e)
        }