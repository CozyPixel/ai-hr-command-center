# 🚀 AI HR Command Center

Hey there! 👋 This is a fun project I built to make hiring a lot easier (and looking much cooler). It's a web app that uses **FastAPI** and **Groq (Llama 3)** to instantly generate ready-to-use job descriptions, interview questions, and test assignments based on whatever position you type in. Plus, I gave it a massive cyberpunk UI overhaul because looking at boring forms all day is exhausting! 🤖✨

### ⚡ Features
* **Work for any job:** Python developers, Italian restaurant chefs, or Twitch streamers — it handles everything.
* **Pure English output:** You can type inputs in any language, but the AI strictly writes the final results in perfect English.
* **Futuristic UI:** Glowing glassmorphic cards with Dark and Light mode toggles.
* **Safe & Secure:** Your API key stays on your machine in a secret `.env` file and never leaks to GitHub.

---

## ⚙️ How to run it yourself

1. Install the libraries:
python -m pip install -r requirements.txt

2. Set up your API key:
Create a file named .env in the root directory of the project and paste your Groq API key inside:
API_KEY=your_actual_groq_api_key_here

3. Launch it!
python -m uvicorn main:app --reload

Now just go to http://127.0.0.1:8000 in your browser and have fun! 🚀
