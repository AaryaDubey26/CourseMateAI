# CourseMateAI 📝

> **CourseMateAI** is a precise document intelligence assistant powered by **Mistral AI** and **RAG (Retrieval-Augmented Generation)**. It allows you to chat with your PDF documents, providing concise and direct answers based solely on the provided context.

---

## 🚀 Features

- **Precise Retrieval**: Uses MMR (Maximum Marginal Relevance) to find the most relevant document chunks.
- **Mistral AI Powered**: Leverages `mistral-small` for reasoning and `mistral-embed` for high-quality embeddings.
- **Persistent Vector Store**: Built on **ChromaDB** for efficient document indexing and retrieval.
- **Streamlit Interface**: Clean and intuitive chat interface for seamless document interaction.
- **Hallucination Prevention**: Strictly answers from the provided context to ensure accuracy.

---

## 🛠️ Project Structure

```text
CourseMateAI-final/
├── main.py              # Streamlit Web Application
├── create_database.py   # Script to build/update the vector database
├── chroma_db/           # Local ChromaDB vector store
├── Sample Data/         # Sample PDFs and text files for testing
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (API Keys)
└── Readme.md            # Project documentation
```

---

## 🧪 Tech Stack

| Layer | Technology |
|---|---|
| **LLM** | Mistral `mistral-small-2506` |
| **Embeddings** | Mistral `mistral-embed` |
| **Vector Store** | ChromaDB |
| **Orchestration** | LangChain |
| **Frontend** | Streamlit |

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/coursemate-ai.git
cd coursemate-ai
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and add your Mistral API Key:
```env
MISTRAL_API_KEY=your_mistral_api_key_here
```
*Get your key at [console.mistral.ai](https://console.mistral.ai)*

---

## 📖 Usage Guide

### Step 1: Initialize the Database
Before running the app, you need to index your documents. By default, `create_database.py` is set to process `Sample Data/GRU.pdf`.
```bash
python create_database.py
```

### Step 2: Launch the CourseMateAI App
Start the Streamlit interface to begin chatting with your documents.
```bash
streamlit run main.py
```

---

## 🤝 Contributing
Feel free to fork this project and submit pull requests for any features or improvements!

## 📄 License
This project is licensed under the MIT License.

