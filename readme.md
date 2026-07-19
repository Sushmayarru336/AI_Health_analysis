# 🩸 AI Blood Report Analyzer & Health Assistant

An AI-powered Streamlit application that analyzes blood test reports, generates a patient-friendly summary, recommends a personalized diet plan, and provides an interactive chatbot to answer follow-up questions about the report.

The application leverages **OpenAI GPT-4o Mini** to transform blood report data into easy-to-understand insights and nutritional recommendations.

---

## ✨ Features

- 📄 Upload a blood report (.txt)
- 📝 Paste blood report text directly
- 🤖 AI-generated blood report summary
- 🥗 Personalized diet recommendations
- 💬 Interactive chatbot for follow-up questions
- 🧠 Chat history maintained during the session
- 🔒 Secure API key management using `.env`
- ⚡ Fast and lightweight Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- OpenAI API (GPT-4o Mini)
- python-dotenv

---

## 📂 Project Structure

```
BloodReportAnalyzer/
│
├── app.py
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/BloodReportAnalyzer.git

cd BloodReportAnalyzer
```

---

### 2. Create a virtual environment (Optional)

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure OpenAI API Key

Create a `.env` file in the project root.

```text
OPENAI_API_KEY=your_openai_api_key
```

Example:

```text
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your default browser.

---

## 📋 How to Use

1. Upload a `.txt` blood report or paste the report text.
2. Click **Analyze Report**.
3. Review the generated:
   - Blood Report Summary
   - Personalized Diet Plan
4. Navigate to the **Ask Questions** tab.
5. Ask follow-up questions about your report and receive AI-generated responses.

---

## 🔄 Application Workflow

```
Blood Report
      │
      ▼
Upload / Paste
      │
      ▼
GPT-4o Mini
      │
      ├──────────────┐
      ▼              ▼
Report Summary   Diet Plan
      │              │
      └──────┬───────┘
             ▼
Store in Session State
             │
             ▼
Interactive AI Chatbot
             │
             ▼
Follow-up Questions
```

---

## 📦 Dependencies

```
streamlit
openai
python-dotenv
```

---

## 📌 Future Improvements

- 📄 PDF blood report upload
- 🖼️ OCR support for scanned reports
- 📊 Blood parameter visualization
- 📈 Trend analysis across multiple reports
- 📥 Download summary and diet plan as PDF
- 👤 Patient profile management
- 🌍 Multi-language support
- 🧠 Retrieval-Augmented Generation (RAG) chatbot
- 📚 Conversation memory across sessions
- ☁️ Cloud deployment

---

## ⚠️ Disclaimer

This application is intended for educational and informational purposes only.

The generated summaries, diet recommendations, and chatbot responses are AI-generated and **do not constitute medical advice, diagnosis, or treatment**. Always consult a qualified healthcare professional regarding any medical concerns or before making healthcare decisions.

---

## 📄 License

This project is licensed under the MIT License.