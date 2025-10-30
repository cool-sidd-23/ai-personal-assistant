# 🤖 AI-Powered Personal Assistant (RAG-Based Chatbot)

A powerful **AI personal assistant** that can read and understand your documents, retrieve information, and answer questions intelligently using **Retrieval-Augmented Generation (RAG)**.

---

## 🚀 Features

- 🧠 Understands and answers questions about uploaded files (PDFs)
- 🔍 Uses **FAISS** for efficient document retrieval
- 💬 Conversational memory for contextual replies
- 🌐 Built with **LangChain** and **OpenAI GPT-4**
- ⚙️ Simple and deployable via **Streamlit Cloud**

---

## 🧠 Tech Stack

| Category | Tools / Libraries |
|-----------|-------------------|
| LLM | OpenAI GPT-4 / Llama 3 |
| Vector DB | FAISS |
| Framework | LangChain |
| Frontend | Streamlit |
| File Parsing | PyPDF |

---

## 🧩 Project Structure

```
ai-assistant/
│
├── app.py              # Streamlit frontend
├── assistant.py        # RAG-based pipeline logic
├── requirements.txt    # Dependencies
└── README.md           # Documentation
```

---

## ⚙️ Setup Instructions

1. **Clone the repo**
   ```bash
   git clone https://github.com/cool-sidd-23/ai-assistant.git
   cd ai-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your OpenAI API key**
   ```bash
   export OPENAI_API_KEY='your_api_key_here'
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

---

## 📚 How It Works

1. Upload a **PDF document**.
2. The system splits the text and generates embeddings.
3. These embeddings are stored in **FAISS**.
4. Your question is matched to the most relevant text chunks.
5. The **LLM** (GPT-4 or Llama) generates a contextual answer.

---

## 🧰 Requirements

```txt
langchain
openai
streamlit
faiss-cpu
tiktoken
pypdf
```

---

## 🚀 Deployment

You can deploy this app for free using:
- [Streamlit Cloud](https://streamlit.io/cloud)
- [Hugging Face Spaces](https://huggingface.co/spaces)

---

## 🧑‍💻 Author

**Siddhartha Gupta**  
🔗 [GitHub](https://github.com/cool-sidd-23) | [LinkedIn](https://www.linkedin.com/in/siddhartha-gupta-789368191/)
