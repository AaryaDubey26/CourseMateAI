# NoteSage

> Document Intelligence powered by Mistral AI + RAG

Upload any PDF and ask questions about it. NoteSage retrieves the most relevant chunks and answers using Mistral's language model — no hallucinations from outside the document.

---
## Project Structure

```
notesage/
├── app.py               # Streamlit UI (upload + chat)
├── main.py              # CLI query interface
├── main_database.py     # One-time DB builder for CLI mode
├── requirements.txt
├── .env                 # your API key (not committed)
└── .gitignore
```

## Stack

| Layer | Tool |
|---|---|
| LLM | Mistral `mistral-small-2506` |
| Embeddings | Mistral `mistral-embed` |
| Vector Store | ChromaDB |
| RAG Framework | LangChain |
| UI | Streamlit |

---

## Setup

**1. Install uv** (if you haven't already)
```bash
pip install uv
```

**2. Clone & enter the project**
```bash
git clone https://github.com/swapnilgour18/notesage.git
cd notesage
```

**3. Create a virtual environment with uv**
```bash
uv venv
```

**4. Activate it**
```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

**5. Install dependencies**
```bash
uv pip install -r requirements.txt
```

**6. Add your Mistral API key**

Create a `.env` file in the project root:
```
MISTRAL_API_KEY=your_key_here
```
Get your key at [console.mistral.ai](https://console.mistral.ai)

---

## Every time you return to the project

```bash
# Activate the venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux

# Run the app
streamlit run app.py
```

---

## Usage

### Option A — Streamlit UI (recommended)
```bash
streamlit run app.py
```
Upload a PDF directly in the browser. No pre-indexing needed.

### Option B — CLI
First build the database from your PDF:
```bash
python main_database.py
```
Then query it:
```bash
python main.py
```

---

