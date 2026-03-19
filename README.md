Trade Opportunities API

📌 Project Overview

This project is a FastAPI-based backend service that analyzes market data and provides AI-generated trade opportunity insights for different sectors in India.

It integrates:

- 🌐 Data collection (DuckDuckGo / fallback)
- 🤖 AI analysis (Google Gemini)
- 📄 Markdown report generation
- 🔐 Authentication
- ⏱ Rate limiting

---

⚙️ Tech Stack

- Backend: FastAPI
- AI Model: Google Gemini (gemini-1.5-flash)
- HTTP Client: Requests
- Environment Management: python-dotenv
- Rate Limiting: SlowAPI
- Language: Python

---

📁 Project Structure

trade-opportunities-api/
│
├── app/
│   ├── main.py
│   ├── routes/
│   │   └── analyze.py
│   ├── services/
│   │   ├── search_service.py
│   │   ├── ai_service.py
│   │   └── report_service.py
│   ├── core/
│   │   ├── auth.py
│   │   └── rate_limiter.py
│   └── models/
│
├── .env
├── requirements.txt
└── README.md

---

🔧 Setup Instructions

1️⃣ Clone or Download Project

git clone <your-repo-link>
cd trade-opportunities-api

---

2️⃣ Create Virtual Environment

python -m venv venv
venv\Scripts\activate

---

3️⃣ Install Dependencies

pip install -r requirements.txt

---

4️⃣ Add Environment Variables

Create ".env" file:

GEMINI_API_KEY=your_api_key_here

---

5️⃣ Run the Server

uvicorn app.main:app --reload

---

📘 API Documentation

Open Swagger UI:

http://127.0.0.1:8000/docs

---

🔗 API Endpoint

GET "/analyze/{sector}"

Example:

/analyze/technology

---

🔐 Authentication

This API uses header-based authentication.

Required Header:

x-api-key: mysecretkey

---

⏱ Rate Limiting

- Limit: 5 requests per minute per user
- Prevents API abuse

---

📊 Response Format

{
  "sector": "technology",
  "report": "# 📊 Market Analysis Report..."
}

---

🧠 Features

- ✔ AI-powered market analysis
- ✔ Markdown report generation
- ✔ Clean architecture (routes, services, core)
- ✔ Authentication (API key)
- ✔ Rate limiting
- ✔ Error handling

---

⚠️ Notes

- DuckDuckGo API may return limited data
- Fallback data ensures system stability
- AI generates insights based on available input

---

🚀 Future Improvements

- Add real-time financial APIs
- Store reports in database
- Add frontend UI
- Deploy on cloud (AWS / Render / Railway)

---

👨‍💻 Author

- Your Name

---

🎯 Conclusion

This project demonstrates a production-ready GenAI backend system with proper architecture, security, and AI integration.
