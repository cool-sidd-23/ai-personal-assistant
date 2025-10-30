import streamlit as st
from assistant import create_qa_chain

st.set_page_config(page_title="🤖 AI Personal Assistant", page_icon="🤖")
st.title("🧠 Advanced AI Personal Assistant (RAG-Based)")

st.write("Upload your documents and chat intelligently with your own data.")

uploaded_file = st.file_uploader("📄 Upload a PDF file", type=["pdf"])

if uploaded_file:
    st.success("File uploaded successfully! Building knowledge base...")
    qa_chain = create_qa_chain(uploaded_file)

    st.info("You can now ask questions about your uploaded file.")
    user_query = st.text_input("💬 Ask a question:")

    if user_query:
        with st.spinner("Thinking..."):
            response = qa_chain.run(user_query)
        st.subheader("🤖 Assistant:")
        st.write(response)
