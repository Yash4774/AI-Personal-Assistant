<div align="center">
  <img src="AIPERSONALASSISTANT/static/logo.png" alt="AI Personal Assistant Logo" width="120" height="120" />
  <h1>🤖 AI Personal Assistant</h1>
  <p>A fast, clean web-based personal assistant powered by <strong>Flask</strong> and <strong>Groq API</strong> for instant Q&A and email summarization.</p>

  <p>
    <img src="https://shields.io" alt="Python" />
    <img src="https://shields.io" alt="Flask" />
    <img src="https://shields.io" alt="Groq" />
    <img src="https://shields.io" alt="HTML5" />
    <img src="https://shields.io" alt="CSS3" />
  </p>
</div>

## ✨ Features

* **Ask Me Anything:** Get fast, accurate answers to general questions in real time.
* **Email Summarizer:** Paste long emails and condense them into clear 2–3 sentence summaries.
* **Ultra-Fast Inference:** Powered by Groq's LPU inference engine using the OpenAI-compatible SDK.
* **Clean Dark UI:** Responsive, distraction-free interface built with custom HTML and CSS.

---

## 📁 Project Structure

```text
AI-Personal-Assistant/
├── main.py                # Flask backend & Groq API integration
├── .env                   # Environment variables (API key - ignored by Git)
├── .gitignore             # Git ignore rules
├── README.md              # Project documentation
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
cd AI-Personal-Assistant
```

### 2. Install Dependencies
```bash
pip install flask python-dotenv openai
```

### 3. Configure Your Environment Variables
Create a `.env` file in the root directory and add your Groq API key:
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

----
