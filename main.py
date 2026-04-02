import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq

# Загружаем переменные из .env
load_dotenv() 

app = FastAPI(title="AI HR Command Center")

# Теперь ключ берется скрытно из файла .env
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class GenerationRequest(BaseModel):
    stack: str       
    level: str       
    company: str     

@app.post("/generate")
async def generate_content(request: GenerationRequest):
    try:
        prompt = f"""
        You are a world-class HR Director and talent acquisition expert.
        Based on the following data, generate high-quality hiring content:

        1. Professional job description (with clear responsibilities and requirements).
        2. 3-4 strong interview questions to assess the candidate's real skills.
        3. A small practical test assignment or case study suitable for this profession.

        Input Data:
        - Position / Skills: {request.stack}
        - Candidate Level: {request.level}
        - Company Info: {request.company}

        CRITICAL RULES:
        1. All output must be strictly in English, regardless of the input language.
        2. Separate the three blocks STRICTLY with the ||| symbols (three vertical bars). 
        Do not write anything else between the blocks. Your response should look exactly like this:
        [Job description text]
        |||
        [Interview questions text]
        |||
        [Test assignment text]
        """

        # Используем быструю и мощную модель Llama 3
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
        )

        return {"result": response.choices[0].message.content}

    except Exception as e:
        print(f"Error during generation: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/", response_class=HTMLResponse)
async def read_index():
    if os.path.exists("index.html"):
        with open("index.html", "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>index.html not found!</h1>"