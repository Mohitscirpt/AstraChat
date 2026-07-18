# 🤖 Gemini AI Chatbot

A simple AI chatbot built using **Python**, **Streamlit**, **LangChain**, and **Google Gemini API**. Users can ask questions and receive AI-generated responses in real time. The chatbot maintains conversation history during the session and provides a clean, interactive chat interface.

---

## 🚀 Features

- 💬 Real-time AI Chat
- 🤖 Powered by Google Gemini 3.5 Flash
- 🧠 Conversation Memory
- 📜 Chat History
- 🗑️ New Chat Button
- ⏳ Loading Spinner
- 🎨 Clean Streamlit UI
- 🔐 API Key using Environment Variables

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini API
- Python Dotenv

---

## 📂 Project Structure

```
new_bot/
│── app.py
│── chatbot.py
│── requirements.txt
│── .env
│── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/gemini-ai-chatbot.git

cd gemini-ai-chatbot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Run the Project

```bash
streamlit run app.py
```

Open your browser:

```
http://localhost:8501
```

---

## 📸 Demo

Type your question and receive an AI-generated response instantly.

Example:

User:

```
What is Artificial Intelligence?
```

Assistant:

```
Artificial Intelligence (AI) is the simulation of human intelligence by machines...
```

---

## 📦 Dependencies

- streamlit
- langchain
- langchain-google-genai
- google-genai
- python-dotenv

---

## 👨‍💻 Author

**Mohit Kumar**

GitHub: https://github.com/yourusername

LinkedIn: https://linkedin.com/in/yourlinkedin

---

## 📄 License

This project is licensed under the MIT License.