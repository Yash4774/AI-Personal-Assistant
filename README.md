<div align="center">
  <img src="https://githubusercontent.com" alt="AI Personal Assistant Logo" width="120" height="120" />
  <h1>🤖 AI Personal Assistant</h1>
  <p>A fast, clean web-based personal assistant powered by <strong>Flask</strong> and <strong>Groq API</strong> for instant Q&A and email summarization.</p>

  <p>
    <a href="https://skillicons.dev">
      <img src="https://skillicons.dev" alt="Tech Stack Icons" />
    </a>
  </p>
</div>

---

## ✨ Features

* **Ask Me Anything:** Get fast, accurate answers to general questions in real time.
* **Email Summarizer:** Paste long emails and condense them into clear 2–3 sentence summaries.
* **Ultra-Fast Inference:** Powered by Groq's LPU inference engine using the OpenAI-compatible SDK.
* **Clean Dark UI:** Responsive, distraction-free interface built with custom HTML and CSS.

---

## 📁 Project Structure

```text
AI-Personal-Assistant/
├── README.md
└── AIPERSONALASSISTANT/
    ├── main.py                # Flask backend & Groq API integration
    ├── .env                   # Environment variables (API key - ignored by Git)
    ├── .gitignore             # Git ignore rules
    ├── static/
    │   ├── style.css          # Custom dark theme styling
    │   └── logo.png           # App logo & favicon
    └── templates/
        └── index.html         # Main web interface
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com
cd AI-Personal-Assistant/AIPERSONALASSISTANT
```

### 2. Install Dependencies
```bash
pip install flask python-dotenv openai
```

### 3. Configure Your Environment Variables
Create a `.env` file inside the `AIPERSONALASSISTANT` folder and add your Groq API key:
```env
OPENAI_API_KEY=gsk_your_actual_groq_api_key_here
```

### 4. Run the Application
```bash
python main.py
```
Open your browser and navigate to **`http://127.0.0.1:5000`**.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python, Flask |
| **AI Engine** | Groq Cloud API (`openai/gpt-oss-20b`) |
| **Frontend** | HTML5, CSS3, JavaScript (Fetch API) |
| **Environment** | `python-dotenv` |
