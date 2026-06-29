# Mu Sigma TDS Onboarding Copilot

An AI-powered onboarding assistant built to streamline the onboarding experience for Technical Decision Scientists (TDSs). The application generates structured project summaries, personalized learning plans, onboarding quizzes, readiness evaluations, and an AI-powered Q&A assistant from KT (Knowledge Transfer) documents.

---

## Features

- 📄 Upload KT Documents (PDF, DOCX, TXT)
- 🤖 AI-generated Project Summary
- 📚 Personalized 5-Day Learning Roadmap
- 📝 Automatic Onboarding Quiz Generation
- 📊 Employee Readiness Evaluation
- 🎯 Knowledge Gap Identification
- 💬 Mentor Question Suggestions
- 🧠 Conversational AI Assistant with Context Memory
- 📥 Downloadable Onboarding Package

---

## Tech Stack

- Python
- Streamlit
- LangGraph
- LangChain
- OpenRouter
- OpenAI Compatible API
- PyPDF
- python-docx

---

## Project Workflow

```
Upload KT Document
        │
        ▼
Generate Project Summary
        │
        ▼
Create Learning Roadmap
        │
        ▼
Generate Knowledge Quiz
        │
        ▼
Employee Answers Quiz
        │
        ▼
Readiness Evaluation
        │
        ▼
Knowledge Gap Analysis
        │
        ▼
Suggested Mentor Questions
        │
        ▼
AI Onboarding Assistant
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/tds-onboarding-copilot.git
```

Navigate into the project:

```bash
cd tds-onboarding-copilot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

---

## Example Use Cases

- New employee onboarding
- Project knowledge transfer
- Internal documentation summarization
- AI-powered learning assistant
- Readiness assessment

---

## Future Enhancements

- Vector Database (RAG)
- Multi-document knowledge base
- Role-specific onboarding
- Authentication
- Admin dashboard
- React + Tailwind frontend
- FastAPI backend
- Cloud deployment

---

## Author

**Aditya Praveen Abraham**

Built during my internship at **Mu Sigma Business Solutions Pvt. Ltd.**