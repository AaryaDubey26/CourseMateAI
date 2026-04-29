import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate

# 1. Page Configuration & Setup
st.set_page_config(page_title="CourseMateAI", page_icon="📝")
st.title("📝 CourseMateAI · Document Intelligence")
load_dotenv()

# 2. Cache resources to prevent reloading on every click
@st.cache_resource
def initialize_rag():
    embedding_model = MistralAIEmbeddings(model="mistral-embed")
    
    vectorstore = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedding_model,
    )
    
    retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 4,
            "fetch_k": 15,
            "lambda_mult": 0.7,
        },
    )
    
    llm = ChatMistralAI(model="mistral-small-2506")
    
    prompt_template = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are CourseMateAI, a precise document intelligence assistant.
            Answer ONLY from the provided context. Be concise and direct.
            If the answer is not present in the context, say:
            "This information is not present in the document." """,
        ),
        (
            "human",
            "Context:\n{context}\n\nQuestion:\n{question}",
        ),
    ])
    
    return retriever, llm, prompt_template

retriever, llm, prompt_template = initialize_rag()

# 3. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Chat Input
if query := st.chat_input("Ask CourseMateAI about your documents..."):
    # User Message
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    # AI Response Logic
    with st.chat_message("assistant"):
        with st.spinner("Analyzing documents..."):
            # Retrieve
            docs = retriever.invoke(query)
            
            if not docs:
                response_text = "No relevant content found in the document."
            else:
                context = "\n\n".join([doc.page_content for doc in docs])
                # Generate
                final_prompt = prompt_template.invoke({"context": context, "question": query})
                ai_response = llm.invoke(final_prompt)
                response_text = ai_response.content
            
            st.markdown(response_text)
            st.session_state.messages.append({"role": "assistant", "content": response_text})