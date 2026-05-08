# ✦ Nova AI

An advanced AI assistant powered by LLaMA 3.3 70B via Groq — fast, free, and intelligent.

## 🚀 Live Demo
[Coming soon after deployment]

## ✨ Features
- 💬 Conversational AI — ask anything
- ⚡ Ultra fast responses via Groq
- 🧠 Powered by LLaMA 3.3 70B
- 🎨 Clean professional UI
- 🆓 100% Free — no quota issues
- 💾 Chat history within session

## 🛠️ Tech Stack
- **Frontend & Backend:** Streamlit
- **AI Model:** LLaMA 3.3 70B Versatile
- **API:** Groq Cloud
- **Hosting:** Render

## ⚙️ Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/Nova_AI.git
cd Nova_AI
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your API key
Get a free key at [console.groq.com](https://console.groq.com) and add it to the code:
```python
API_KEY = "your_groq_key_here"
```

### 4. Run the app
```bash
streamlit run nova_ai.py
```

Open `http://localhost:8501` in your browser.

## 🌐 Deploy on Render
1. Push code to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set **Start Command:**
```
streamlit run nova_ai.py --server.port $PORT --server.address 0.0.0.0
```
5. Add environment variable:
   - Key: `GROQ_API_KEY`
   - Value: your Groq API key
6. Click Deploy!

## 📁 Project Structure
```
Nova_AI/
├── nova_ai.py        # Main application
├── requirements.txt  # Dependencies
└── README.md         # This file
```

## 🔐 Security
Never commit your API key to GitHub. Use environment variables for production.

## 📄 License
MIT License — free to use and modify.

---
Built by Aswathy Salikumar
