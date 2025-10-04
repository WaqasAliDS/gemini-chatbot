from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from google.genai import types

# Initialize Gemini Client with API Key
client = genai.Client(api_key="AIzaSyCeXo277kiobXtTRLM5ARy90oCu64sa0Kg")  # <-- replace with your real key

# Pydantic request model
class QuestionRequest(BaseModel):
    question: str

# FastAPI app
app = FastAPI(title="Gemini Chatbot API")

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to Gemini Chatbot API!"}

# Function to get Gemini response
def get_gemini_response(question: str) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash",   # ✅ latest Gemini model
        contents=f"You are a helpful assistant. Answer this clearly:\n{question}",
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_budget=0)  # disables chain-of-thought style reasoning
        )
    )
    return response.text

# API endpoint to ask a question
@app.post("/chat")
def ask_question(req: QuestionRequest):
    answer = get_gemini_response(req.question)
    return {"question": req.question, "answer": answer}
